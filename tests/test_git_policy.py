"""Testes da política de git (`tools/git_policy.py`)."""

import re
import sys
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent.parent / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import claude_commit_gate as hook
import git_policy

PRE_COMMIT_CONFIG = ".pre-commit-config.yaml"


class TestPreCommitConfig(unittest.TestCase):
    """Os tipos de commit do hook conventional-pre-commit e os prefixos de branch são a mesma lista."""

    def test_commit_types_match_branch_types(self):
        config = (TOOLS_DIR.parent / PRE_COMMIT_CONFIG).read_text(encoding="utf-8")
        block = config.split("id: conventional-pre-commit", 1)[1]
        args = re.search(r"args: \[([^\]]*)\]", block).group(1)
        self.assertEqual(tuple(arg.strip() for arg in args.split(",")), git_policy.ALLOWED_TYPES)

    def test_ruff_pin_matches_requirements(self):
        config = (TOOLS_DIR.parent / PRE_COMMIT_CONFIG).read_text(encoding="utf-8")
        requirements = (TOOLS_DIR.parent / "requirements-dev.txt").read_text(encoding="utf-8")
        hook_version = re.search(r"ruff-pre-commit\s+rev: v(\S+)", config).group(1)
        self.assertIn(f"ruff=={hook_version}", requirements)


class TestBranchNames(unittest.TestCase):
    def test_accepted(self):
        for branch in (
            "main",
            "develop",
            "feat/chapter-select",
            "fix/ch00-rank",
            "chore/ci",
            "docs/gate-piloto",
            "feat/arc1/sorting",
        ):
            self.assertEqual(git_policy.branch_name_problems(branch), [], branch)

    def test_rejected(self):
        for branch in ("feature/x", "doc/x", "feat/", "feat/Tela", "feat/com espaço", "hotfix", "master"):
            self.assertEqual(len(git_policy.branch_name_problems(branch)), 1, branch)


class TestPullRequests(unittest.TestCase):
    def test_work_branch_targets_develop(self):
        self.assertEqual(git_policy.pull_request_problems("feat/x", "develop"), [])

    def test_main_only_from_develop_or_hotfix(self):
        self.assertEqual(git_policy.pull_request_problems("develop", "main"), [])
        self.assertEqual(git_policy.pull_request_problems("fix/crash", "main"), [])
        self.assertEqual(len(git_policy.pull_request_problems("feat/x", "main")), 1)

    def test_other_targets_rejected(self):
        self.assertEqual(len(git_policy.pull_request_problems("feat/x", "feat/y")), 1)


class TestPrePush(unittest.TestCase):
    def test_blocks_protected_branches(self):
        for branch in ("main", "develop"):
            self.assertEqual(len(git_policy.pre_push_problems(f"refs/heads/{branch}")), 1, branch)

    def test_allows_work_branch_and_blocks_bad_name(self):
        self.assertEqual(git_policy.pre_push_problems("refs/heads/feat/x"), [])
        self.assertEqual(len(git_policy.pre_push_problems("refs/heads/wip")), 1)

    def test_ignores_tags_and_empty_ref(self):
        self.assertEqual(git_policy.pre_push_problems("refs/tags/v0.1"), [])
        self.assertEqual(git_policy.pre_push_problems(""), [])


class TestCommandLine(unittest.TestCase):
    def test_usage_errors(self):
        self.assertEqual(git_policy.main([]), git_policy.EXIT_VIOLATION)
        self.assertEqual(git_policy.main(["branch"]), git_policy.EXIT_VIOLATION)
        self.assertEqual(git_policy.main(["commit-msg", "x"]), git_policy.EXIT_VIOLATION)

    def test_branch_pr_and_push_commands(self):
        self.assertEqual(git_policy.main(["branch", "feat/x"]), git_policy.EXIT_OK)
        self.assertEqual(git_policy.main(["pr", "feat/x", "main"]), git_policy.EXIT_VIOLATION)
        pushing_main = {git_policy.REMOTE_BRANCH_ENV: "refs/heads/main"}
        self.assertEqual(git_policy.main(["pre-push"], pushing_main), git_policy.EXIT_VIOLATION)
        self.assertEqual(git_policy.main(["pre-push"], {}), git_policy.EXIT_OK)


class TestClaudeCommitHook(unittest.TestCase):
    def test_commit_runs_gate(self):
        self.assertEqual(hook.decide('git commit -m "feat: x"', "feat/x"), hook.ACTION_RUN_GATE)
        self.assertEqual(hook.decide('git add . && git commit -m "fix: y"', "fix/y"), hook.ACTION_RUN_GATE)

    def test_push_to_protected_is_blocked(self):
        self.assertEqual(hook.decide("git push origin main", "feat/x"), hook.ACTION_BLOCK_PUSH)
        self.assertEqual(hook.decide("git push origin HEAD:develop", "feat/x"), hook.ACTION_BLOCK_PUSH)
        self.assertEqual(hook.decide("git push", "main"), hook.ACTION_BLOCK_PUSH)

    def test_push_of_work_branch_is_allowed(self):
        self.assertEqual(hook.decide("git push -u origin feat/x", "feat/x"), hook.ACTION_NONE)
        self.assertEqual(hook.decide("git push", "feat/x"), hook.ACTION_NONE)

    def test_git_mentioned_in_text_does_not_trigger(self):
        heredoc = "cat > doc.md <<'EOF'\n- tenta `git commit` ou `git push` na main\nEOF"
        self.assertEqual(hook.decide(heredoc, "main"), hook.ACTION_NONE)
        self.assertEqual(hook.decide('echo "git push origin main"', "main"), hook.ACTION_NONE)

    def test_git_with_global_options_and_chains(self):
        self.assertEqual(hook.decide("cd repo && git -C . push origin main", "feat/x"), hook.ACTION_BLOCK_PUSH)
        self.assertEqual(hook.decide("git -c user.name=x commit -m 'feat: x'", "feat/x"), hook.ACTION_RUN_GATE)

    def test_unrelated_commands(self):
        self.assertEqual(hook.decide("git status", "main"), hook.ACTION_NONE)
        self.assertEqual(hook.decide("python -m unittest", "main"), hook.ACTION_NONE)

    def test_bad_payload_is_allowed(self):
        self.assertEqual(hook.main("não é json"), hook.EXIT_ALLOW)
        self.assertEqual(hook.main('{"tool_input": {"command": "ls"}}'), hook.EXIT_ALLOW)


if __name__ == "__main__":
    unittest.main()
