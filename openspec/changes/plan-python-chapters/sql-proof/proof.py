import random,time,sys
from minisql import DB,SqlError
R=random.Random(7); cs=['BR','JP','US','PT',None]
players=[(i,('mochi_' if i%9==0 else 'nick')+str(i),R.choice([None,*range(1,60)]),R.choice(cs),R.choice([0,0,50,900]),f"2026-11-{1+i%28:02d} {i%24:02d}:{i%60:02d}:00") for i in range(1,301)]
gifts=[(i,R.randint(1,300),R.randint(1,40),R.choice([None,10,20,100]),f"2026-12-{1+i%28:02d} 03:{i%60:02d}:00") for i in range(1,1501)]
summ=[(i,R.randint(20,300),R.choice(['SSR','SR','R']),f"2026-12-{1+R.randint(0,27):02d} 12:00:00") for i in range(1,1501)]
T={'players':(['player_id','nickname','level','country','gems','created_at'],players),'gifts':(['gift_id','from_id','to_id','gems','sent_at'],gifts),'summons':(['summon_id','player_id','rarity','summoned_at'],summ)}
Q={
'3.1 SELECT/LIMIT':"SELECT nickname, level, country FROM players ORDER BY player_id LIMIT 10",
'3.1 WHERE':"SELECT * FROM gifts WHERE gems >= 20 AND NOT from_id < 100",
'3.2 IN':"SELECT player_id FROM players WHERE country IN ('BR','JP') AND level NOT IN (1,2,3)",
'3.2 LIKE':"SELECT player_id FROM players WHERE nickname LIKE 'mochi%'",
'3.2 ORDER BY':"SELECT player_id, level FROM players ORDER BY level DESC, player_id",
'3.3 NULL':"SELECT player_id FROM players WHERE country IS NULL OR level IS NOT NULL AND country <> 'BR'",
'3.3 COUNT/AVG':"SELECT COUNT(*), COUNT(level), AVG(level), SUM(gems), MIN(level), MAX(level) FROM players",
'COUNT DISTINCT':"SELECT COUNT(DISTINCT player_id) AS people, COUNT(*) FROM summons",
'3.4 GROUP BY':"SELECT to_id, COUNT(*) AS total, SUM(gems) FROM gifts GROUP BY to_id",
'3.4 HAVING':"SELECT to_id, COUNT(*) AS total FROM gifts GROUP BY to_id HAVING COUNT(*) > 35 ORDER BY total DESC, to_id",
'3.5 INNER JOIN':"SELECT g.gift_id, p.nickname FROM gifts g JOIN players p ON p.player_id = g.to_id",
'3.5 LEFT JOIN':"SELECT p.player_id FROM players p LEFT JOIN summons s ON s.player_id = p.player_id WHERE s.summon_id IS NULL",
'3.6 JOIN que multiplica':"SELECT g.to_id, COUNT(*), SUM(g.gems) FROM gifts g JOIN summons s ON s.player_id = g.to_id GROUP BY g.to_id",
'3.6 CASE':"SELECT CASE WHEN level IS NULL THEN 'review' WHEN level < 10 THEN 'block' ELSE 'free' END AS status, COUNT(*) FROM players GROUP BY status",
'3.7 subconsulta':"SELECT player_id FROM players WHERE level > (SELECT AVG(level) FROM players)",
'3.7 correlacionada':"SELECT p.player_id FROM players p WHERE EXISTS (SELECT 1 FROM summons s WHERE s.player_id = p.player_id AND s.rarity = 'SSR')",
'IN + subconsulta':"SELECT COUNT(*) FROM gifts WHERE to_id IN (SELECT player_id FROM summons WHERE rarity = 'SSR')",
'4.2 CTE':"WITH a AS (SELECT to_id, COUNT(*) AS n FROM gifts GROUP BY to_id), b AS (SELECT * FROM a WHERE n > 35) SELECT p.nickname, b.n FROM b JOIN players p ON p.player_id = b.to_id",
'CTE dentro de subconsulta':"WITH a AS (SELECT to_id, COUNT(*) AS n FROM gifts GROUP BY to_id) SELECT to_id FROM a WHERE n > (SELECT AVG(n) FROM a)",
'4.2 ROW_NUMBER':"SELECT player_id, summon_id, ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY summoned_at, summon_id) AS visit FROM summons",
'4.3 LAG':"WITH d AS (SELECT summoned_at AS dia, COUNT(*) AS n FROM summons GROUP BY summoned_at) SELECT dia, n, n - LAG(n) OVER (ORDER BY dia) AS diff FROM d",
'4.3 soma acumulada':"SELECT summoned_at, SUM(COUNT(*)) OVER (ORDER BY summoned_at) AS total FROM summons GROUP BY summoned_at",
'4.3 acumulada com empate':"SELECT summon_id, SUM(summon_id) OVER (ORDER BY summoned_at) FROM summons",
'4.4 RANK':"SELECT player_id, RANK() OVER (PARTITION BY country ORDER BY level DESC) FROM players WHERE level IS NOT NULL",
'BETWEEN/aritmética':"SELECT player_id, gems * 2 + 1 FROM players WHERE level BETWEEN 10 AND 20 AND (gems % 3 = 0 OR gems > 100)",
}
def mine():
    db=DB()
    for n,(c,r) in T.items(): db.load(n,c,r)
    return db
if __name__=='__main__':
    db=mine()
    try:
        import sqlite3
        o=sqlite3.connect(':memory:'); o.execute('PRAGMA case_sensitive_like=ON')
        for n,(c,r) in T.items(): o.execute(f"CREATE TABLE {n} ({','.join(c)})"); o.executemany(f"INSERT INTO {n} VALUES ({','.join('?'*len(c))})",r)
    except ImportError: o=None
    nz=lambda rows:[tuple(round(x,9) if isinstance(x,float) else x for x in r) for r in rows]
    key=lambda r:[(x is not None,str(type(x)),x if x is not None else 0) for x in r]
    bad=0;worst=(0,'')
    for n,q in Q.items():
        t=time.perf_counter()
        try: got=db.run(q)[1]
        except Exception as e: print('ERRO',n,repr(e)); bad+=1; continue
        ms=(time.perf_counter()-t)*1000; worst=max(worst,(ms,n))
        if o:
            w=o.execute(q).fetchall(); a,b=nz(got),nz(w)
            top='ORDER BY' in q.split(')')[-1]
            if (a!=b) if top else sorted(a,key=key)!=sorted(b,key=key): bad+=1; print('DIFERENTE',n,len(a),len(b),a[:2],b[:2])
    print(f"{len(Q)} consultas, {bad} problemas, oráculo={'sqlite' if o else 'nenhum'}, mais lenta {worst[0]:.0f} ms ({worst[1]})")
    # sem oráculo: checagem por definição
    a=sorted(db.run("SELECT player_id, summon_id FROM summons QUALIFY ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY summoned_at DESC, summon_id DESC) = 1")[1])
    last={}
    for s in summ:
        if s[1] not in last or (s[3],s[0])>last[s[1]]: last[s[1]]=(s[3],s[0])
    print('QUALIFY',a==sorted((p,v[1]) for p,v in last.items()))
    db.files['summons.parquet']=db.tb['summons']; print('arquivo',db.run("SELECT COUNT(*) FROM 'summons.parquet'")[1])
    print('datas',db.run("SELECT DATE_DIFF('hour','2026-12-01 10:00:00','2026-12-02 13:00:00'), DATE_DIFF('day','2026-12-01 23:00:00','2026-12-03 01:00:00')")[1])
    db.run("CREATE TABLE bans (player_id INTEGER PRIMARY KEY, made_by TEXT NOT NULL, checked_by TEXT NOT NULL)")
    db.run("INSERT INTO bans VALUES (1,'mc','iris'),(2,'mc','iris')")
    def err(q):
        try: db.run(q); return 'PASSOU'
        except SqlError as e: return str(e)
    print(err("INSERT INTO bans VALUES (3,'mc','iris'),(1,'mc','iris')"),'| linhas',db.run("SELECT COUNT(*) FROM bans")[1])
    print(err("INSERT INTO bans VALUES (4,'mc',NULL)"))
    db.run("BEGIN");db.run("DELETE FROM bans");db.run("UPDATE players SET gems = 0");db.run("ROLLBACK")
    print('ROLLBACK',db.run("SELECT COUNT(*) FROM bans")[1],db.run("SELECT SUM(gems) > 0 FROM players")[1] if 0 else '')
    db.run("UPDATE bans SET checked_by='yara' WHERE player_id=2"); db.run("DELETE FROM bans WHERE player_id=1"); print('UPDATE/DELETE',db.run("SELECT * FROM bans")[1])
    for q in ("SELEC * FROM players","SELECT nick FROM players","SELECT * FROM player","SELECT country, level FROM players GROUP BY country","SELECT * FROM players WHERE COUNT(*) > 1","SELECT player_id FROM players p JOIN summons s ON s.player_id = p.player_id","SELECT * FROM gifts a JOIN gifts b ON a.gems < b.gift_id","SELECT * FROM players WHERE","SELECT nickname level FROM players LIMIT 1"): 
        t=time.perf_counter(); print(' -',q[:48],'=>',err(q),f"({(time.perf_counter()-t)*1000:.0f} ms)")
    print('linhas de código',sum(1 for _ in open('minisql.py',encoding='utf-8')))
