"""Executor do Python digitado: o que roda, o que é barrado e como o erro volta."""

import ast
import copy
import os
import pickle
import sys
import unittest
from unittest import mock

GAME_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "game"))
if GAME_DIR not in sys.path:
    sys.path.insert(0, GAME_DIR)

from engines.core.contracts import SUPPORTED_LANGUAGES
from engines.python_runner.class_rules import created_attributes
from engines.python_runner.errors import MAX_DETAIL_LENGTH, ErrorKind, shorten
from engines.python_runner.instrument import OPERATOR_SYMBOLS
from engines.python_runner.operations import OPERATORS, build_builtins
from engines.python_runner.project_files import importable_names
from engines.python_runner.runner import MAX_SOURCE_CHARS, run_code
from engines.python_runner.syntax_rules import ALLOWED_METHODS, FORBIDDEN_NAMES
from engines.screenplay.python_errors import PYTHON_ERROR_LINES, describe_error


class RunnerTestCase(unittest.TestCase):
    def assert_stops(self, source, kind, line_no=1):
        error = run_code(source).error
        self.assertIsNotNone(error, source)
        self.assertEqual((error.kind, error.line_no), (kind, line_no), source)
        return error

    def assert_prints(self, source, *lines):
        outcome = run_code(source)
        self.assertIsNone(outcome.error, source)
        self.assertEqual(outcome.output, lines, source)


class ChapterOneCodeTests(RunnerTestCase):
    """Os conceitos do Cap. 1 rodam como no Python de verdade."""

    def test_variable_text_and_f_string(self):
        self.assert_prints('player_name = "Ana"\nprint("Good morning,", player_name)', "Good morning, Ana")
        self.assert_prints('name = "Ana"\nprint(f"Welcome, {name}! {1.5:.2f}")', "Welcome, Ana! 1.50")

    def test_text_methods_and_types(self):
        self.assert_prints('print("  LuNa ".strip().lower())', "luna")
        self.assert_prints('print("300" + "50", int("300") + int("50"))', "30050 350")
        self.assert_prints('print(type("a"), 350 >= 500)', "<class 'str'> False")

    def test_conditions(self):
        source = 'days = 3\nif days <= 1:\n    print("ACTIVE")\nelif days <= 7 and not days == 5:\n    print("RESTING")'
        self.assert_prints(source, "RESTING")

    def test_lists_and_loops(self):
        self.assert_prints('top = ["a", "b", "c", "d"]\nprint(top[0], top[0:3])', "a ['a', 'b', 'c']")
        source = "total = 0\nbig = []\nfor n in [1, 5, 9]:\n    total += n\n    if n > 2:\n        big.append(n)\n"
        self.assert_prints(source + "print(total, len(big))", "15 2")

    def test_list_of_dicts_in_a_tested_function(self):
        source = (
            "def count_active(players):\n"
            "    total = 0\n"
            "    for player in players:\n"
            '        if int(player["matches"]) >= 1:\n'
            "            total = total + 1\n"
            "    return total\n"
            'assert count_active([{"matches": "3"}, {"matches": "0"}]) == 1\n'
            'print("ok")'
        )
        self.assert_prints(source, "ok")

    def test_variables_keep_only_simple_values(self):
        outcome = run_code('name = "Ana"\nlevel = 3\nitems = [1]\ndef f():\n    return 1')
        self.assertEqual(outcome.variables, {"name": "Ana", "level": 3})

    def test_in_place_add_keeps_the_same_list(self):
        self.assert_prints("a = b = [1]\na += [2]\nprint(b)", "[1, 2]")
        self.assert_prints('count = {"br": 1}\ncount["br"] += 1\nprint(count)', "{'br': 2}")

    def test_blank_lines_and_empty_code(self):
        self.assert_prints("")
        self.assert_prints('print("a")\nprint()\nprint("b")', "a", "", "b")


class TryExceptTests(RunnerTestCase):
    """O `try/except` de 2.1: pega o erro do dado, nunca os freios do executor."""

    def test_only_the_named_error_is_caught(self):
        source = 'try:\n    x = int("")\nexcept {}:\n    print("skipped")'
        self.assert_prints(source.format("ValueError"), "skipped")
        self.assert_prints(source.format("(KeyError, ValueError) as error"), "skipped")
        self.assert_stops(source.format("KeyError"), ErrorKind.VALUE, 2)

    def test_bare_except_catches_every_python_error(self):
        self.assert_prints('try:\n    print(1 / 0)\nexcept:\n    print("hidden")', "hidden")

    def test_no_except_swallows_the_brakes(self):
        for clause in ("except:", "except Exception:"):
            self.assert_stops(f"while True:\n    try:\n        pass\n    {clause}\n        pass", ErrorKind.ENDLESS)
            inner = f"try:\n    while True:\n        pass\n{clause}\n    pass"
            self.assert_stops(inner, ErrorKind.ENDLESS, 2)
            self.assert_stops(f'try:\n    x = "a" * 10 ** 9\n{clause}\n    pass', ErrorKind.TOO_BIG, 2)

    def test_what_could_swallow_a_brake_is_refused(self):
        self.assert_stops("try:\n    pass\nfinally:\n    pass", ErrorKind.NOT_YET)
        self.assert_stops("try:\n    print(nope)\nexcept BaseException:\n    pass", ErrorKind.NAME, 3)

    def test_errors_inside_errors_are_measured(self):
        self.assert_stops("e = ValueError(1)\nfor i in range(60):\n    e = ValueError(e, e)", ErrorKind.TOO_BIG, 3)


class FriendlyErrorTests(RunnerTestCase):
    def test_syntax_errors_point_at_the_line(self):
        self.assert_stops('print("oi)', ErrorKind.SYNTAX_QUOTE)
        self.assert_stops('x = 1\nprint("oi"', ErrorKind.SYNTAX_BRACKET, 2)
        self.assert_stops("if 1\n    pass", ErrorKind.SYNTAX_COLON)
        self.assert_stops("if 1:\nprint(1)", ErrorKind.SYNTAX_INDENT, 2)
        self.assert_stops("x = = 1", ErrorKind.SYNTAX)

    def test_runtime_errors_point_at_the_line(self):
        self.assert_stops('"a" + 1', ErrorKind.TYPE)
        self.assert_stops('x = 1\nint("abc")', ErrorKind.VALUE, 2)
        self.assert_stops("x = [1]\nprint(x[3])", ErrorKind.INDEX, 2)
        self.assert_stops("1 / 0", ErrorKind.ZERO_DIVISION)
        self.assert_stops("assert 1 == 2", ErrorKind.ASSERTION)

    def test_error_inside_a_function_blames_the_inner_line(self):
        self.assert_stops("def f(x):\n    return x + 1\nf('a')", ErrorKind.TYPE, 2)

    def test_detail_names_what_is_missing(self):
        self.assertEqual(self.assert_stops("print(Ana)", ErrorKind.NAME).detail, "Ana")
        self.assertEqual(self.assert_stops('x = {}\nx["level"]', ErrorKind.KEY, 2).detail, "'level'")

    def test_variable_used_before_being_stored_in_the_function(self):
        self.assert_stops("total = 0\ndef add():\n    total += 1\nadd()", ErrorKind.LOCAL_NAME, 3)

    def test_output_before_the_error_is_kept(self):
        outcome = run_code('print("a")\nprint(b)')
        self.assertEqual((outcome.output, outcome.error.line_no), (("a",), 2))

    def test_every_kind_has_a_sentence_in_every_language(self):
        self.assertEqual(set(PYTHON_ERROR_LINES), set(ErrorKind))
        for kind, texts in PYTHON_ERROR_LINES.items():
            self.assertEqual(set(texts), set(SUPPORTED_LANGUAGES), kind)

    def test_sentence_shows_code_with_braces_as_typed(self):
        error = self.assert_stops('print(f"{1:99999}")', ErrorKind.NOT_YET)
        self.assertIn("{1:99999}", describe_error(error, "pt_br"))

    def test_the_terminal_shows_the_name_python_gives_the_error(self):
        names = {'int("")': "ValueError", '{}["a"]': "KeyError", "print(x)": "NameError", "if": "SyntaxError"}
        for code, name in names.items():
            with self.subTest(code=code):
                self.assertTrue(describe_error(run_code(code).error, "pt_br").startswith(f"{name} · "))

    def test_long_detail_is_cut(self):
        self.assertEqual(len(shorten("x" * 100)), MAX_DETAIL_LENGTH)


class SandboxTests(RunnerTestCase):
    """Nada do jogador chega ao disco, à rede ou ao interior do Python."""

    def test_imports_and_later_chapters_are_refused_before_running(self):
        refused = (
            ("import os", ErrorKind.IMPORT_NAME),
            ("from os import path", ErrorKind.IMPORT_NAME),
            ("from datetime import *", ErrorKind.IMPORT_NAME),
            ("from . import datetime", ErrorKind.IMPORT_NAME),
            ("class A:\n    x = 1", ErrorKind.NOT_YET),
        )
        for source, kind in refused:
            outcome = run_code('print("ran")\n' + source)
            self.assertEqual((outcome.error.kind, outcome.output), (kind, ()), source)

    def test_import_reaches_only_the_project_files(self):
        files = {"tools": "def double(n):\n    return n * 2\n\ndef stuck():\n    while True:\n        pass"}
        self.assertEqual(run_code("from tools import double\nprint(double(4))", files).output, ("8",))
        self.assertEqual(run_code("from tools import double as twice\nprint(twice(4))", files).output, ("8",))
        cases = (
            ("from tools import triple", ErrorKind.IMPORT_NAME, "triple"),
            ("from tool import double", ErrorKind.IMPORT_NAME, "from tool import double"),
            ("import os", ErrorKind.IMPORT_NAME, "import os"),
            ("from tools import __builtins__", ErrorKind.NOT_ALLOWED, "__builtins__"),
            ("from tools import double as open", ErrorKind.NOT_ALLOWED, "double as open"),
            ("import tools\ntools.double", ErrorKind.NOT_YET, "tools.double"),
        )
        for source, kind, detail in cases:
            with self.subTest(source=source):
                error = run_code(source, files).error
                self.assertEqual((error.kind, error.detail), (kind, detail))
        error = run_code("from tools import stuck, double\n\nstuck()", files).error
        self.assertEqual((error.kind, error.line_no), (ErrorKind.ENDLESS, 3))

    def test_open_reads_only_the_data_files_of_the_challenge(self):
        files = {"players.csv": '"Rei, o Breve",Portugal\nZeca,Brazil\n', "tools": "x = 1"}
        start = 'import csv\nwith open("players.csv") as file:\n    '
        rows = run_code(start + "for row in csv.reader(file):\n        print(row[0])", files)
        self.assertEqual(rows.output, ("Rei, o Breve", "Zeca"))
        self.assertEqual(run_code(start + 'print([line.split(",")[0] for line in file])', files).error, None)
        cases = (
            ('open("/etc/passwd")', ErrorKind.NOT_ALLOWED),
            ('open("tools")', ErrorKind.NOT_ALLOWED),
            ('open("players.csv", "w")', ErrorKind.ARGUMENTS),
            ("read = open", ErrorKind.NOT_ALLOWED),
            ("def open(name): return name", ErrorKind.NOT_ALLOWED),
            ('open("players.csv").write("x")', ErrorKind.NOT_YET),
            ("import players.csv", ErrorKind.IMPORT_NAME),
            ("from csv import writer", ErrorKind.IMPORT_NAME),
            ("with 3 as file:\n    pass", ErrorKind.TYPE),
            ('with open("players.csv") as file:\n    while True: pass', ErrorKind.ENDLESS),
        )
        for source, kind in cases:
            with self.subTest(source=source):
                self.assertEqual(run_code(source, files).error.kind, kind)

    def test_a_class_makes_cards_with_their_own_data(self):
        player = (
            "class Player:\n    def __init__(self, name, days):\n        self.name = name\n        self.days = days\n"
            "    def came_back(self):\n        return self.days > 1\n"
        )
        ana = player + 'ana = Player("Ana", 2)\n'
        self.assertEqual(run_code(ana + "print(ana.name, ana.came_back())").output, ("Ana True",))
        suspect = (
            "from player import Player\nclass Suspect(Player):\n    def __init__(self, name, days, reason):\n"
            "        super().__init__(name, days)\n        self.reason = reason\n"
            'x7 = Suspect("x7", 1, "no level")\nprint(x7.name, x7.came_back(), x7.reason)'
        )
        self.assertEqual(run_code(suspect, {"player": player}).output, ("x7 False no level",))
        cases = (
            ("ana.level", ErrorKind.ATTRIBUTE),
            ("ana.format", ErrorKind.NOT_YET),
            ("ana.name = 3", ErrorKind.NOT_YET),
            ("ana.__class__", ErrorKind.NOT_ALLOWED),
            ("ana.__init__(1, 2)", ErrorKind.NOT_ALLOWED),
            ("Player()", ErrorKind.ARGUMENTS),
            ("ana.came_back(1)", ErrorKind.ARGUMENTS),
            ("ana + 1", ErrorKind.TYPE),
            ('"text".days', ErrorKind.ATTRIBUTE),
        )
        for source, kind in cases:
            with self.subTest(source=source):
                self.assertEqual(run_code(ana + source).error.kind, kind)

    def test_a_class_never_opens_a_way_around_the_brakes(self):
        cases = (
            ("class A:\n    def format(self): pass\nf = '{:9999999}'.format", ErrorKind.NOT_YET),
            ("class A:\n    def go(self):\n        self.gi_frame = 1\n(x for x in [1]).gi_frame", ErrorKind.NOT_YET),
            ("class A:\n    def go(self):\n        self.mro = 1\nA.mro()", ErrorKind.NOT_YET),
            ("class A(metaclass=print):\n    pass", ErrorKind.NOT_YET),
            ("@print\nclass A:\n    pass", ErrorKind.NOT_YET),
            ("class A:\n    print(1)", ErrorKind.NOT_YET),
            ("class A:\n    def __del__(self): pass", ErrorKind.NOT_ALLOWED),
            ("def __init__(self): pass", ErrorKind.NOT_ALLOWED),
            ("class A:\n    def __init__(self):\n        self.__init__()\nA()", ErrorKind.NOT_ALLOWED),
            ("class A:\n    def go(self):\n        self.go()\nA().go()", ErrorKind.ENDLESS),
            ("class A:\n    def go(self):\n        while True: pass\nA().go()", ErrorKind.ENDLESS),
            ("class A:\n    def go(self, other):\n        other.x = 1", ErrorKind.NOT_YET),
        )
        for source, kind in cases:
            with self.subTest(source=source):
                self.assertEqual(run_code(source).error.kind, kind)
        names = created_attributes([ast.parse("class A:\n    def level(self):\n        self.format = self.days")])
        self.assertEqual(names, {"level"})

    def test_a_class_cannot_hide_its_size_from_the_brakes(self):
        """Cada um destes códigos congelava o jogo."""
        grow = "for i in range(40):\n    x = {}\nprint(x)"
        rows = "rows = [[] for i in range(40)]\ne = ValueError(rows[0])\nfor i in range(39):\n"
        rows += "    rows[i].append(rows[i + 1])\n    rows[i].append(rows[i + 1])\n"
        view = "class A:\n    def go(self):\n        self.mapping = 1\nx = 1\n"
        cases = (
            ("class I(int):\n    def bit_length(self): return 0\nI(9) ** I(999999999)", ErrorKind.NOT_YET),
            ("class D(dict):\n    def keys(self): return []\nx = 1\n" + grow.format("D(a=x, b=x)"), ErrorKind.NOT_YET),
            ("class L(list):\n    def go(self): pass\nx = 1\n" + grow.format("L([x, x]).go"), ErrorKind.NOT_YET),
            ("class L(Exception):\n    def go(self): pass\nx = 1\n" + grow.format("L(x, x).go"), ErrorKind.NOT_YET),
            (view + grow.format("{1: x, 2: x}.keys().mapping"), ErrorKind.NOT_YET),
            (rows + "raise e", ErrorKind.TOO_BIG),
        )
        for code, kind in cases:
            with self.subTest(code=code):
                self.assertEqual(run_code(code).error.kind, kind)

    def test_raise_stops_the_program_and_shows_its_message(self):
        for source, detail in (
            ('raise ValueError("totals differ")', "ValueError: totals differ"),
            ("raise ValueError", "ValueError"),
            ("raise ValueError()", "ValueError"),
            ('def f():\n    raise ValueError("x" * 90)\nf()', f"ValueError: {'x' * 47}…"),
        ):
            with self.subTest(source=source):
                error = run_code(source + '\nprint("after")').error
                self.assertEqual((error.kind, error.detail), (ErrorKind.RAISED, detail))
        self.assert_stops('raise "text"', ErrorKind.TYPE, 1)
        self.assert_stops("raise", ErrorKind.OTHER, 1)
        caught = 'try:\n    raise ValueError("no")\nexcept ValueError:\n    print("caught")'
        self.assertEqual(run_code(caught).output, ("caught",))
        self.assert_stops('try:\n    while True: pass\nexcept:\n    raise ValueError("no")', ErrorKind.ENDLESS, 2)

    def test_a_data_file_is_not_importable(self):
        names = importable_names({"players.csv": "", "local_time": ""})
        self.assertEqual(names, ("local_time", "csv", "datetime", "json"))

    def test_json_text_becomes_lists_and_dictionaries(self):
        self.assertEqual(run_code('import json\nprint(json.loads("[1, 2]")[1])').output, ("2",))
        for source, kind in (
            ('json.loads("[1, 2")', ErrorKind.VALUE),
            ("json.loads([1])", ErrorKind.TYPE),
            ('json.loads("[1]", parse_int=str)', ErrorKind.ARGUMENTS),
            ("json.dumps([1])", ErrorKind.NOT_YET),
        ):
            with self.subTest(source=source):
                self.assertEqual(run_code("import json\n" + source).error.kind, kind)

    def test_a_date_gives_its_parts_and_nothing_else(self):
        start = 'from datetime import datetime\nmoment = datetime.fromisoformat("2026-03-10T03:12:00")\n'
        self.assertEqual(run_code(start + "print(moment.hour, moment.minute, moment.year)").output, ("3 12 2026",))
        cases = (
            ("moment.hour()", ErrorKind.TYPE),
            ('"03:12".hour', ErrorKind.ATTRIBUTE),
            ("moment.hour = 4", ErrorKind.NOT_YET),
            ("moment.tzinfo", ErrorKind.NOT_YET),
            ('moment.strftime("%H")', ErrorKind.NOT_YET),
            ('datetime.fromisoformat("today")', ErrorKind.VALUE),
        )
        for source, kind in cases:
            with self.subTest(source=source):
                self.assertEqual(run_code(start + source).error.kind, kind)

    def test_dangerous_names_are_refused(self):
        for name in FORBIDDEN_NAMES:
            self.assert_stops(f'{name}("x")', ErrorKind.NOT_ALLOWED)

    def test_python_internals_are_unreachable(self):
        sources = ("(1).__class__", "__builtins__", "__import__('os')", "_dj_tick = 1", "def f(__x):\n    pass")
        for source in sources:
            self.assertEqual(run_code(source).error.kind, ErrorKind.NOT_ALLOWED, source)

    def test_format_method_and_loose_methods_are_refused(self):
        self.assert_stops('"{0.x}".format(1)', ErrorKind.NOT_YET)
        self.assert_stops("a = []\nadd = a.append", ErrorKind.NOT_YET, 2)

    def test_type_does_not_create_classes(self):
        self.assert_stops('type("A", (), {})', ErrorKind.ARGUMENTS)

    def test_type_of_a_type_does_not_reach_the_metaclass(self):
        source = 'T = type(type(1))\nN = T("N", (type(1),), {})\nx = N(9)'
        self.assert_stops(source, ErrorKind.NOT_YET, 1)

    def test_constants_without_brakes_are_refused(self):
        for source in ('x = b"a" * 10 ** 10', 'x = b"%300000000d" % 1', "x = 1j", "x = ..."):
            with self.subTest(source=source):
                self.assert_stops(source, ErrorKind.NOT_YET)

    def test_builtins_are_only_the_listed_ones(self):
        expected = {
            "abs", "bool", "dict", "enumerate", "float", "int", "len", "list", "max", "min",
            "print", "range", "round", "set", "sorted", "str", "sum", "super", "type", "__build_class__",
            "Exception", "IndexError", "KeyError", "NameError", "TypeError", "ValueError", "ZeroDivisionError",
        }  # fmt: skip
        self.assertEqual(set(build_builtins(mock.Mock())), expected)

    def test_a_run_leaves_nothing_for_the_next_one(self):
        run_code("secret = 1\nprint = 2")
        self.assert_stops("secret", ErrorKind.NAME)
        self.assert_prints("print(1)", "1")

    def test_operators_match_between_the_two_tables(self):
        self.assertEqual(set(OPERATOR_SYMBOLS.values()), set(OPERATORS))
        self.assertNotIn("extend", ALLOWED_METHODS)


class BrakeTests(RunnerTestCase):
    """Código que nunca acaba ou cresce sem parar é interrompido, com a linha certa."""

    def test_endless_code_stops(self):
        self.assert_stops("while True:\n    pass", ErrorKind.ENDLESS)
        self.assert_stops("a = [1]\nfor x in a:\n    a.append(x)", ErrorKind.ENDLESS, 2)
        self.assert_stops("def f():\n    f()\nf()", ErrorKind.ENDLESS)

    def test_lambda_runs_and_cannot_escape_the_brakes(self):
        cards = 'cards = [{"id": "a", "points": 1}, {"id": "b", "points": 0}, {"id": "c", "points": 1}]\n'
        ordered = 'for card in sorted(cards, key=lambda card: card["points"], reverse=True):\n    print(card["id"])'
        self.assertEqual(run_code(cards + ordered).output, ("a", "c", "b"))
        self.assertEqual(run_code("f = lambda: 0\nprint(f())").output, ("0",))
        self.assert_stops("f = lambda: f()\nf()", ErrorKind.ENDLESS, 1)
        self.assert_stops("f = lambda n: f(n - 1) + f(n - 1) if n else 1\nf(40)", ErrorKind.ENDLESS, 1)
        self.assert_stops("f = lambda: open('x')\nf()", ErrorKind.NOT_ALLOWED, 1)

    def test_comprehension_and_set_run_and_cannot_escape_the_brakes(self):
        self.assertEqual(run_code("print([n * 2 for n in [1, 2, 3] if n > 1])").output, ("[4, 6]",))
        self.assertEqual(run_code('print(sorted(set(["b", "a", "b"])))').output, ("['a', 'b']",))
        self.assertEqual(run_code("print(len({n % 2 for n in range(9)}), {n: n for n in [1]})").output, ("2 {1: 1}",))
        self.assertEqual(run_code("print(sum(n for n in [1, 2]))").output, ("3",))
        sources = (
            "[a for a in range(9000) for b in range(9000)]",
            "set(a for a in range(9000) for b in range(9000))",
            "values = [1]\n[values.append(n) for n in values]",
        )
        for source in sources:
            with self.subTest(source=source), mock.patch("engines.python_runner.limits.MAX_SECONDS", 60.0):
                self.assertEqual(run_code(source).error.kind, ErrorKind.ENDLESS)
        self.assert_stops('x = "a" * 1000\nprint({x + str(n) for n in range(100)})', ErrorKind.TOO_BIG, 2)
        self.assert_stops("[open('x') for n in [1]]", ErrorKind.NOT_ALLOWED, 1)

    def test_clock_stops_slow_steps(self):
        with mock.patch("engines.python_runner.limits.MAX_SECONDS", -1.0):
            self.assert_stops("for x in [1]:\n    pass", ErrorKind.SLOW)

    def test_huge_values_stop_before_being_built(self):
        for source in ("9 ** 9 ** 9", '"a" * 10 ** 9', "[0] * 10 ** 9", "range(10 ** 12)", "round(5, -(10 ** 9))"):
            self.assert_stops(source, ErrorKind.TOO_BIG)

    def test_values_that_double_every_turn_stop(self):
        bodies = (
            ("a = []", "a = [a, a]", 3),
            ('a = "ab"', 'a = f"{a}{a}"', 3),
            ('a = "ab"', "a += a", 3),
            ("a = [1]", "a[0:0] = a", 3),
            ("a = {}", 'a = {"x": a, "y": a}.values()', 3),
            ("a = []", "b = []\n    b.append(a)\n    b.append(a)\n    a = b", None),
        )
        for start, body, line_no in bodies:
            error = run_code(f"{start}\nwhile True:\n    {body}").error
            self.assertEqual(error.kind, ErrorKind.TOO_BIG, body)
            self.assertIn(line_no, (None, error.line_no), body)

    def test_list_grown_by_append_is_measured_before_being_walked(self):
        grow = 'x = "a" * 1000\nvalues = []\nfor i in range(100):\n    values.append(x)\n'
        for use in ("print(values)", "text = str(values)", 'text = f"{values}"', "print(1, end=values)"):
            with self.subTest(use=use):
                self.assert_stops(grow + use, ErrorKind.TOO_BIG, 5)
        # Leva quase 1 s: sem afastar o relógio, um computador ocupado para antes pelo tempo.
        with mock.patch("engines.python_runner.limits.MAX_SECONDS", 60.0):
            self.assert_stops(
                "x = [0] * 100\nvalues = []\nfor i in range(20000):\n    values.append(x)\ntotal = sum(values, [])",
                ErrorKind.TOO_BIG,
                5,
            )

    def test_correct_long_loops_are_not_accused(self):
        self.assert_prints("a = []\nfor i in range(8000):\n    a += [i]\nprint(len(a))", "8000")
        self.assert_prints("a = []\nwhile len(a) < 8000:\n    a.append(1)\nprint(len(a))", "8000")

    def test_in_place_add_also_stops_growing(self):
        self.assert_stops("a = [1]\nwhile True:\n    a += a", ErrorKind.TOO_BIG, 3)

    def test_old_style_formatting_and_wide_formats_are_refused(self):
        self.assert_stops('"%9999999d" % 1', ErrorKind.NOT_YET)
        self.assert_stops('width = 9\nf"{1:{width}}"', ErrorKind.NOT_YET, 2)

    def test_too_much_output_stops(self):
        self.assert_stops('while True:\n    print("x" * 1000)', ErrorKind.TOO_BIG, 2)

    def test_absurd_sources_do_not_crash(self):
        self.assert_stops("x" * (MAX_SOURCE_CHARS + 1), ErrorKind.TOO_BIG, None)
        for source in ("(" * 3000, "-" * 3900 + "1", "a\x00", "[" * 150 + "]" * 150):
            self.assertIsNotNone(run_code(source))


class SaveSafetyTests(unittest.TestCase):
    def test_kinds_keep_the_value_written_in_old_saves(self):
        self.assertEqual({kind.name.lower() for kind in ErrorKind}, {kind.value for kind in ErrorKind})
        self.assertEqual(
            {kind.value for kind in ErrorKind},
            {
                *("syntax", "syntax_quote", "syntax_bracket", "syntax_colon", "syntax_indent", "name", "local_name"),
                *("type", "value", "index", "key", "zero_division", "assertion", "not_yet", "not_allowed"),
                *("endless", "slow", "too_big", "other", "attribute", "import_name", "raised", "arguments"),
            },
        )

    def test_outcome_survives_a_save(self):
        outcome = run_code('name = "Ana"\nprint(name)\nprint(other)')
        self.assertEqual(pickle.loads(pickle.dumps(outcome)), outcome)
        self.assertEqual(copy.deepcopy(outcome), outcome)


if __name__ == "__main__":
    unittest.main()
