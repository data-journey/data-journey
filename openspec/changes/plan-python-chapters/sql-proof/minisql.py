"""Prova técnica: SQL didático em Python puro (só biblioteca padrão)."""
import re, copy
from datetime import datetime
from functools import cmp_to_key
class SqlError(Exception): pass
TOK=re.compile(r"\s*(?:--[^\n]*\n?|(?P<num>\d+(?:\.\d+)?)|(?P<str>'(?:[^']|'')*')|(?P<id>[A-Za-z_]\w*)|(?P<op><>|<=|>=|!=|\|\||[-+*/%(),.<>=;]))")
AGG={'COUNT','SUM','AVG','MIN','MAX'}; RANKS={'ROW_NUMBER','RANK','DENSE_RANK','LAG','LEAD'}
RES={'FROM','WHERE','GROUP','HAVING','QUALIFY','ORDER','LIMIT','JOIN','LEFT','INNER','ON','AS','AND','OR','NOT','THEN','ELSE','END','WHEN','UNION','ASC','DESC','IN','IS','LIKE','BETWEEN','SET','VALUES','SELECT','BY','CASE'}
def lex(s):
    out=[];p=0;s=s.rstrip()
    while p<len(s):
        m=TOK.match(s,p)
        if not m or m.end()==p: raise SqlError(f"Não entendi perto de: {s[p:p+15]!r}")
        p=m.end()
        if m['num']: out.append(('num',float(m['num']) if '.' in m['num'] else int(m['num'])))
        elif m['str']: out.append(('str',m['str'][1:-1].replace("''","'")))
        elif m['id']: out.append(('id',m['id']))
        elif m['op']: out.append(('op',m['op']))
    return out+[('eof','fim')]
class P:
    def __init__(s,t): s.t=lex(t); s.i=0
    def up(s,k=0):
        a=s.t[min(s.i+k,len(s.t)-1)]; return a[1].upper() if a[0] in('id','op') else None
    def acc(s,*w):
        if all(s.up(k)==x for k,x in enumerate(w)): s.i+=len(w); return True
        return False
    def exp(s,*w):
        if not s.acc(*w): raise SqlError(f"Esperava {' '.join(w)}, mas veio {s.t[s.i][1]!r}")
    def name(s):
        k,v=s.t[s.i]
        if k!='id' or v.upper() in RES: raise SqlError(f"Esperava um nome, mas veio {v!r}")
        s.i+=1; return v
    def lst(s,f):
        o=[f()]
        while s.acc(','): o.append(f())
        return o
    def stmt(s):
        w=s.up()
        if w in('SELECT','WITH'): r=s.query()
        elif s.acc('CREATE','TABLE'): r=s.create()
        elif s.acc('INSERT','INTO'):
            t=s.name(); c=None
            if s.acc('('): c=s.lst(s.name); s.exp(')')
            if s.acc('VALUES'):
                def row(): s.exp('('); v=s.lst(s.expr); s.exp(')'); return v
                r=('insert',t,c,s.lst(row),None)
            else: r=('insert',t,c,None,s.query())
        elif s.acc('UPDATE'):
            t=s.name(); s.exp('SET')
            def st(): n=s.name(); s.exp('='); return n,s.expr()
            r=('update',t,s.lst(st),s.expr() if s.acc('WHERE') else None)
        elif s.acc('DELETE','FROM'): r=('delete',s.name(),s.expr() if s.acc('WHERE') else None)
        elif w in('BEGIN','COMMIT','ROLLBACK'): s.i+=1; r=(w.lower(),)
        else: raise SqlError(f"Não conheço o comando {s.t[s.i][1]!r}")
        s.acc(';')
        if s.t[s.i][0]!='eof': raise SqlError(f"Sobrou texto depois do comando: {s.t[s.i][1]!r}")
        return r
    def create(s):
        t=s.name(); s.exp('('); cols=[];keys=[];nn=[]
        def item():
            if s.acc('PRIMARY','KEY') or s.acc('UNIQUE'): s.exp('('); keys.append(s.lst(s.name)); s.exp(')'); return
            c=s.name(); cols.append(c)
            if s.t[s.i][0]=='id' and s.up() not in('PRIMARY','NOT','UNIQUE'): s.i+=1
            while True:
                if s.acc('PRIMARY','KEY') or s.acc('UNIQUE'): keys.append([c])
                elif s.acc('NOT','NULL'): nn.append(c)
                else: return
        s.lst(item); s.exp(')'); return ('create',t,cols,keys,nn)
    def query(s):
        ct=[]
        if s.acc('WITH'):
            def one(): n=s.name(); s.exp('AS'); s.exp('('); q=s.query(); s.exp(')'); return n,q
            ct=s.lst(one)
        s.exp('SELECT'); q=dict(ctes=ct,distinct=s.acc('DISTINCT'),frm=None,joins=[],where=None,group=[],having=None,qualify=None,order=[],limit=None)
        q['cols']=s.lst(s.col)
        if s.acc('FROM'):
            q['frm']=s.src()
            while True:
                if s.acc('LEFT'): s.acc('OUTER'); k='left'; s.exp('JOIN')
                elif s.acc('JOIN') or s.acc('INNER','JOIN'): k='inner'
                else: break
                sr=s.src(); s.exp('ON'); q['joins'].append((k,sr,s.expr()))
        if s.acc('WHERE'): q['where']=s.expr()
        if s.acc('GROUP','BY'): q['group']=s.lst(s.expr)
        if s.acc('HAVING'): q['having']=s.expr()
        if s.acc('QUALIFY'): q['qualify']=s.expr()
        if s.acc('ORDER','BY'): q['order']=s.lst(s.ordi)
        if s.acc('LIMIT'): q['limit']=s.t[s.i][1]; s.i+=1
        return ('query',q)
    def ordi(s):
        e=s.expr(); d=s.acc('DESC')
        if not d: s.acc('ASC')
        return e,d
    def col(s):
        if s.acc('*'): return ('star',None),None
        if s.up(1)=='.' and s.up(2)=='*': n=s.name(); s.i+=2; return ('star',n),None
        a=s.i; e=s.expr(); return e,s.alias() or (e[2] if e[0]=='col' else ' '.join(str(x[1]) for x in s.t[a:s.i]))
    def alias(s):
        if s.acc('AS'): return s.name()
        if s.t[s.i][0]=='id' and s.up() not in RES: return s.name()
    def src(s):
        if s.acc('('): q=s.query(); s.exp(')'); return q,s.alias() or 'sub'
        if s.t[s.i][0]=='str': f=s.t[s.i][1]; s.i+=1; return f,s.alias() or f
        n=s.name(); return n,s.alias() or n
    def expr(s,lv=0):
        if lv==0:
            l=s.expr(1)
            while s.acc('OR'): l=('or',l,s.expr(1))
            return l
        if lv==1:
            l=s.expr(2)
            while s.acc('AND'): l=('and',l,s.expr(2))
            return l
        if lv==2: return ('not',s.expr(2)) if s.acc('NOT') else s.comp()
        ops=[('||',),('+','-'),('*','/','%')]
        if lv-3<3:
            l=s.expr(lv+1)
            while s.up() in ops[lv-3]: o=s.up(); s.i+=1; l=('bin',o,l,s.expr(lv+1))
            return l
        if s.acc('-'): return ('bin','-',('lit',0),s.expr(6))
        return s.atom()
    def comp(s):
        l=s.expr(3)
        while True:
            u=s.up()
            if u in('=','<>','!=','<','>','<=','>='): s.i+=1; l=('cmp',u,l,s.expr(3)); continue
            if s.acc('IS'): n=s.acc('NOT'); s.exp('NULL'); l=('isnull',l,n); continue
            n=u=='NOT' and s.up(1) in('IN','LIKE','BETWEEN')
            if n: s.i+=1
            if s.acc('IN'):
                s.exp('('); r=('sub',s.query()) if s.up() in('SELECT','WITH') else s.lst(s.expr); s.exp(')'); l=('in',l,r)
            elif s.acc('LIKE'): l=('like',l,s.expr(3))
            elif s.acc('BETWEEN'): a=s.expr(3); s.exp('AND'); b=s.expr(3); l=('and',('cmp','>=',l,a),('cmp','<=',l,b))
            else: return l
            if n: l=('not',l)
    def atom(s):
        k,v=s.t[s.i]
        if k in('num','str'): s.i+=1; return ('lit',v)
        if s.acc('NULL'): return ('lit',None)
        if s.acc('EXISTS'): s.exp('('); q=s.query(); s.exp(')'); return ('exists',q)
        if s.acc('('):
            e=('scalar',s.query()) if s.up() in('SELECT','WITH') else s.expr(); s.exp(')'); return e
        if s.acc('CASE'):
            w=[];e=('lit',None)
            while s.acc('WHEN'): c=s.expr(); s.exp('THEN'); w.append((c,s.expr()))
            if s.acc('ELSE'): e=s.expr()
            s.exp('END'); return ('case',w,e)
        n=s.name()
        if s.acc('.'): return ('col',n,s.name())
        if s.acc('('):
            f=n.upper(); d=s.acc('DISTINCT'); a=[]
            if s.acc('*'): a=['*']; s.exp(')')
            elif not s.acc(')'): a=s.lst(s.expr); s.exp(')')
            if s.acc('OVER'):
                s.exp('('); pa=s.lst(s.expr) if s.acc('PARTITION','BY') else []; o=s.lst(s.ordi) if s.acc('ORDER','BY') else []; s.exp(')')
                return ('win',f,a,pa,o)
            return ('agg',f,a,d) if f in AGG else ('fn',f,a)
        return ('col',None,n)
def okey(v): return (0,0) if v is None else (2,v) if isinstance(v,str) else (1,v)
def srt(rows,ks):
    rows=list(rows)
    for f,d in reversed(ks): rows.sort(key=lambda r:okey(f(r)),reverse=d)
    return rows
def has(e,tag):
    if isinstance(e,(tuple,list)):
        if e and e[0]==tag: return True
        if e and e[0]=='query': return False
        return any(has(x,tag) for x in e)
    return False
def wins(e,out):
    if isinstance(e,(tuple,list)):
        if e and e[0]=='win': out.append(e)
        elif not(e and e[0]=='query'):
            for x in e: wins(x,out)
    return out
def aggv(f,vals,d,star):
    if star: return len(vals)
    vals=[v for v in vals if v is not None]
    if d: vals=list(dict.fromkeys(vals))
    if f=='COUNT': return len(vals)
    if not vals: return None
    return {'SUM':sum,'MIN':min,'MAX':max,'AVG':lambda x:sum(x)/len(x)}[f](vals)
class Env:
    __slots__=('row','outer','group','win')
    def __init__(s,row,outer=None,group=None): s.row=row;s.outer=outer;s.group=group;s.win={}
class DB:
    def __init__(s,step_limit=2_000_000): s.tb={}; s.meta={}; s.files={}; s.snap=None; s.limit=step_limit; s.steps=0
    def load(s,n,cols,rows): s.tb[n]=(cols,[dict(zip(cols,r)) for r in rows]); s.meta[n]=([],[])
    def run(s,sql):
        s.steps=0; s.cache={}; s.ct={}; a=P(sql).stmt(); k=a[0]
        if k=='query': return s.q(a,{},None)
        if k=='begin': s.snap=copy.deepcopy((s.tb,s.meta)); return
        if k=='rollback': s.tb,s.meta=s.snap; s.snap=None; return
        if k=='commit': s.snap=None; return
        if k=='create': s.tb[a[1]]=(a[2],[]); s.meta[a[1]]=(a[3],a[4]); return
        cols,rows=s.table(a[1],{})
        if k=='insert':
            new=[[s.ev(e,Env({})) for e in r] for r in a[3]] if a[3] else s.q(a[4],{},None)[1]
            c=a[2] or cols
            for r in new:
                if len(r)!=len(c): raise SqlError("Número de valores diferente do número de colunas")
            res=rows+[{**dict.fromkeys(cols),**dict(zip(c,r))} for r in new]
        elif k=='update':
            res=[]
            for r in rows:
                e=Env({a[1]:r}); res.append({**r,**{c:s.ev(x,e) for c,x in a[2]}} if a[3] is None or s.ev(a[3],e) else r)
        else: res=[r for r in rows if a[2] is not None and not s.ev(a[2],Env({a[1]:r}))]
        keys,nn=s.meta[a[1]]
        for key in keys:
            seen=set()
            for r in res:
                v=tuple(r[c] for c in key)
                if None in v: continue
                if v in seen: raise SqlError(f"Chave repetida em {a[1]}: {', '.join(key)} = {', '.join(map(str,v))}")
                seen.add(v)
        for c in nn:
            if any(r[c] is None for r in res): raise SqlError(f"{c} não pode ficar vazio")
        s.tb[a[1]]=(cols,res)
    def table(s,n,ct):
        for d in (ct,s.tb,s.files):
            if n in d: return d[n]
        raise SqlError(f"Não existe a tabela {n}. Existem: {', '.join(sorted({**ct,**s.tb,**s.files}))}")
    def q(s,ast,ct,outer):
        q=ast[1]; ct=dict(ct)
        def src(x):
            if isinstance(x[0],tuple):
                c,r=s.q(x[0],ct,outer); return x[1],c,[dict(zip(c,v)) for v in r]
            c,r=s.table(x[0],ct); return x[1],c,r
        for n,sub in q['ctes']: c,r=s.q(sub,ct,outer); ct[n]=(c,[dict(zip(c,v)) for v in r]); s.ct=ct
        shape=[]; envs=[Env({},outer)]
        if q['frm']:
            al,c,rows=src(q['frm']); shape=[(al,c)]; envs=[Env({al:r},outer) for r in rows]
        for kind,sr,on in q['joins']:
            al,c,rows=src(sr); shape.append((al,c)); nul=dict.fromkeys(c); out=[]
            idx=None; eq=on
            if on[0]=='cmp' and on[1]=='=' and on[2][0]=='col'==on[3][0]:
                l,r=on[2],on[3]
                if l[1]==al: l,r=r,l
                if r[1]==al and l[1]!=al:
                    idx={}
                    for row in rows:
                        if row.get(r[2]) is not None: idx.setdefault(row.get(r[2]),[]).append(row)
                    if rows and r[2] not in rows[0]: raise SqlError(f"Não existe a coluna {r[2]} em {al}")
            for e in envs:
                hit=False
                for row in (idx.get(s.ev(l,e),()) if idx is not None else rows):
                    n=Env({**e.row,al:row},outer)
                    s.tick()
                    if idx is not None or s.ev(on,n): out.append(n); hit=True
                if not hit and kind=='left': out.append(Env({**e.row,al:nul},outer))
            envs=out
        if q['where'] is not None:
            if has(q['where'],'agg'): raise SqlError("WHERE filtra linhas; para filtrar grupos, use HAVING")
            envs=[e for e in envs if s.ev(q['where'],e)]
        cols=[]
        for e,n in q['cols']:
            if e[0]=='star': cols+=[(('col',al,c),c) for al,cs in shape if e[1] in(None,al) for c in cs]
            else: cols.append((e,n))
        amap={n:e for e,n in cols}; real={c for _,cs in shape for c in cs}
        def res(e):
            if e[0]=='col' and e[1] is None and e[2] not in real and e[2] in amap: return amap[e[2]]
            if e[0]=='lit' and type(e[1]) is int and 0<e[1]<=len(cols): return cols[e[1]-1][0]
            return e
        def deep(e):
            if isinstance(e,tuple) and e and e[0]=='query': return e
            if isinstance(e,tuple) and e and e[0]=='col': return res(e)
            return type(e)(deep(x) for x in e) if isinstance(e,(tuple,list)) else e
        grp=[res(e) for e in q['group']]; hav=q['having'] and deep(q['having']); qua=q['qualify'] and deep(q['qualify'])
        order=[(deep(res(e)),d) for e,d in q['order']]
        if grp or hav or has([e for e,_ in cols],'agg'):
            g={}
            for e in envs: g.setdefault(tuple(s.ev(x,e) for x in grp),[]).append(e)
            if not grp and not g: g[()]=[]
            for e,n in cols:
                if e[0]=='col' and e not in grp and not any(x[0]=='col' and x[2]==e[2] for x in grp): raise SqlError(f"{e[2]} precisa estar no GROUP BY ou dentro de uma conta")
            envs=[Env(v[0].row if v else {},outer,v) for v in g.values()]
            if hav: envs=[e for e in envs if s.ev(hav,e)]
        for w in wins([cols,qua,order],[]): s.window(w,envs)
        if qua: envs=[e for e in envs if s.ev(qua,e)]
        envs=srt(envs,[(lambda e,x=x:s.ev(x,e),d) for x,d in order])
        rows=[tuple(s.ev(x,e) for x,_ in cols) for e in envs]
        if q['distinct']: rows=list(dict.fromkeys(rows))
        if q['limit'] is not None: rows=rows[:q['limit']]
        return [n for _,n in cols],rows
    def window(s,w,envs):
        _,f,a,pa,o=w; parts={}
        for e in envs: parts.setdefault(tuple(s.ev(x,e) for x in pa),[]).append(e)
        for es in parts.values():
            es=srt(es,[(lambda e,x=x:s.ev(x,e),d) for x,d in o]); ks=[tuple(s.ev(x,e) for x,_ in o) for e in es]
            vals=[None if not a else 1 if a[0]=='*' else s.ev(a[0],e) for e in es]; rk=dr=0; j=0
            for i,e in enumerate(es):
                if i==0 or ks[i]!=ks[i-1]: rk=i+1; dr+=1
                if f=='ROW_NUMBER': v=i+1
                elif f=='RANK': v=rk
                elif f=='DENSE_RANK': v=dr
                elif f in('LAG','LEAD'):
                    n=s.ev(a[1],e) if len(a)>1 else 1; k=i-n if f=='LAG' else i+n
                    v=vals[k] if 0<=k<len(es) else s.ev(a[2],e) if len(a)>2 else None
                elif f in AGG:
                    if i==0 or ks[i]!=ks[i-1]:
                        j=i+1
                        while j<len(es) and (not o or ks[j]==ks[i]): j+=1
                        cur=aggv(f,vals[:j],False,a[0]=='*')
                    v=cur
                else: raise SqlError(f"{f} não funciona com OVER")
                e.win[id(w)]=v; e.win[repr(w)]=v
    def sub(s,q,v):
        # subconsulta que não usa a linha de fora roda uma vez só
        if id(q) not in s.cache:
            try: s.cache[id(q)]=s.q(q,s.ct,None)[1]
            except SqlError as e:
                if 'Não existe a coluna' not in str(e): raise
                s.cache[id(q)]=None
        r=s.cache[id(q)]
        return s.q(q,s.ct,v)[1] if r is None else r
    def tick(s):
        s.steps+=1
        if s.steps>s.limit: raise SqlError("A consulta ficou grande demais. Confira o JOIN.")
    def ev(s,e,v):
        k=e[0]
        if k=='lit': return e[1]
        if k=='col':
            x=v
            while x is not None:
                if e[1]:
                    if e[1] in x.row:
                        if e[2] in x.row[e[1]]: return x.row[e[1]][e[2]]
                        raise SqlError(f"Não existe a coluna {e[2]} em {e[1]}")
                else:
                    h=[r for r in x.row.values() if e[2] in r]
                    if len(h)>1: raise SqlError(f"{e[2]} existe em mais de uma tabela. Diga de qual.")
                    if h: return h[0][e[2]]
                x=x.outer
            raise SqlError(f"Não existe a coluna {(e[1]+'.' if e[1] else '')+e[2]}")
        s.tick()
        if k=='and':
            a=s.ev(e[1],v)
            if a is not None and not a: return 0
            b=s.ev(e[2],v)
            if b is not None and not b: return 0
            return None if a is None or b is None else 1
        if k=='or':
            a=s.ev(e[1],v)
            if a: return 1
            b=s.ev(e[2],v)
            if b: return 1
            return None if a is None or b is None else 0
        if k=='not': a=s.ev(e[1],v); return None if a is None else int(not a)
        if k=='isnull': return int((s.ev(e[1],v) is None)!=e[2])
        if k=='cmp':
            a,b=s.ev(e[2],v),s.ev(e[3],v)
            if a is None or b is None: return None
            if e[1]=='=': return int(a==b)
            if e[1] in('<>','!='): return int(a!=b)
            if isinstance(a,str)!=isinstance(b,str): raise SqlError(f"Não dá para comparar texto com número: {a!r} e {b!r}")
            return int({'<':a<b,'>':a>b,'<=':a<=b,'>=':a>=b}[e[1]])
        if k=='bin':
            a,b=s.ev(e[2],v),s.ev(e[3],v)
            if a is None or b is None: return None
            if e[1]=='||': return f"{a}{b}"
            if isinstance(a,str) or isinstance(b,str): raise SqlError("Conta com texto não funciona")
            if e[1] in '/%' and b==0: return None
            return {'+':lambda:a+b,'-':lambda:a-b,'*':lambda:a*b,'/':lambda:a/b,'%':lambda:a%b}[e[1]]()
        if k=='in':
            a=s.ev(e[1],v); l=[r[0] for r in s.sub(e[2][1],v)] if isinstance(e[2],tuple) else [s.ev(x,v) for x in e[2]]
            if a is None: return None if l else 0
            return 1 if a in l else None if None in l else 0
        if k=='like':
            a,b=s.ev(e[1],v),s.ev(e[2],v)
            if a is None or b is None: return None
            return int(re.fullmatch(''.join('.*' if c=='%' else '.' if c=='_' else re.escape(c) for c in b),str(a),re.S) is not None)
        if k=='case': return next((s.ev(r,v) for c,r in e[1] if s.ev(c,v)),None) if any(s.ev(c,v) for c,_ in e[1]) else s.ev(e[2],v)
        if k=='scalar': r=s.sub(e[1],v); return r[0][0] if r else None
        if k=='exists': return int(bool(s.sub(e[1],v)))
        if k=='agg':
            if v.group is None: raise SqlError(f"{e[1]} precisa de um grupo de linhas")
            st=e[2]==['*']; return aggv(e[1],v.group if st else [s.ev(e[2][0],g) for g in v.group],e[3],st)
        if k=='win': return v.win[repr(e)]
        if k=='fn':
            f=e[1]; a=[s.ev(x,v) for x in e[2]]
            if f=='COALESCE': return next((x for x in a if x is not None),None)
            if None in a: return None
            if f=='ROUND': return round(a[0]+1e-12,a[1] if len(a)>1 else 0)
            if f in('LOWER','UPPER'): return getattr(a[0],f.lower())()
            if f=='LENGTH': return len(a[0])
            if f=='DATE_DIFF':
                x,y=datetime.fromisoformat(a[1]),datetime.fromisoformat(a[2]); n={'minute':60,'hour':3600,'day':86400}[a[0]]
                return int(y.timestamp()//n)-int(x.timestamp()//n) if n!=86400 else (y.date()-x.date()).days
            raise SqlError(f"Não conheço a função {f}")
        raise SqlError(k)
    ct={}
