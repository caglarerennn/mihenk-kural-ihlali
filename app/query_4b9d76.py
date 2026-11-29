def q(cur, x):
    cur.execute("SELECT * FROM t WHERE a = '" + x + "'")
