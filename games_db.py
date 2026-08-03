#!/usr/bin/env python3
"""GameRank DB — query, filter, rank 225 games stored in SQLite."""
import json, sqlite3, os, sys

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
DB = os.path.join(DATA_DIR, 'games.db')

def connect():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

def init():
    c = connect()
    c.execute('''
        CREATE TABLE IF NOT EXISTS games (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            metacritic INTEGER,
            main_story REAL,
            main_extra REAL,
            completionist REAL,
            all_styles REAL,
            slug TEXT,
            year INTEGER
        )
    ''')
    c.commit()
    c.close()

def seed():
    """Idempotent — only inserts when table is empty."""
    c = connect()
    if c.execute('SELECT COUNT(*) c FROM games').fetchone()['c'] > 0:
        return 0
    mc = json.load(open(os.path.join(DATA_DIR, 'metacritic_scores.json')))
    hltb = json.load(open(os.path.join(DATA_DIR, 'hltb_times.json')))
    years = {}
    yf = os.path.join(DATA_DIR, 'game_years.json')
    if os.path.exists(yf):
        years = json.load(open(yf))
    n = 0
    for name, info in mc.items():
        h = hltb.get(name) or {}
        c.execute(
            'INSERT INTO games (name, metacritic, main_story, main_extra, completionist, all_styles, slug, year) '
            'VALUES (?,?,?,?,?,?,?,?)',
            (name, info.get('score'),
             float(h['main_story']) if h.get('main_story') is not None else None,
             float(h['main_extra']) if h.get('main_extra') is not None else None,
             float(h['completionist']) if h.get('completionist') is not None else None,
             float(h['all_styles']) if h.get('all_styles') is not None else None,
             info.get('slug'),
             years.get(name))
        )
        n += 1
    c.commit()
    c.close()
    return n

def run(sql, args=()):
    c = connect()
    rows = c.execute(sql, args).fetchall()
    c.close()
    return rows

def top(n=10):
    return run('SELECT name, metacritic FROM games ORDER BY metacritic DESC LIMIT ?', (n,))

def longest(n=10):
    return run('SELECT name, metacritic, all_styles FROM games '
               'WHERE all_styles IS NOT NULL ORDER BY all_styles DESC LIMIT ?', (n,))

def search(term):
    return run('SELECT name, metacritic FROM games '
               'WHERE lower(name) LIKE lower(?) ORDER BY metacritic DESC', (f'%{term}%',))

def above(score, n=25):
    return run('SELECT name, metacritic FROM games WHERE metacritic >= ? ORDER BY metacritic DESC LIMIT ?', (score, n))

def stats():
    return run('SELECT COUNT(*) c, AVG(metacritic) avg FROM games')[0]

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    cmd = sys.argv[1]
    if cmd == 'seed':
        print(f"seeded {seed()} games (0 = already had data)")
    elif cmd == 'top':
        for r in top(int(sys.argv[2]) if len(sys.argv) > 2 else 10):
            print(f"{r['name']}  —  {r['metacritic']}")
    elif cmd == 'longest':
        for r in longest(int(sys.argv[2]) if len(sys.argv) > 2 else 10):
            print(f"{r['name']}  —  {r['all_styles']:.1f}h  ({r['metacritic']})")
    elif cmd == 'search':
        for r in search(sys.argv[2]):
            print(f"{r['name']}  —  {r['metacritic']}")
    elif cmd == 'above':
        for r in above(int(sys.argv[2])):
            print(f"{r['name']}  —  {r['metacritic']}")
    elif cmd == 'stats':
        s = stats()
        print(f"games={s['c']} avg_score={s['avg']:.1f}")
    else:
        print(f"unknown command: {cmd}")

if __name__ == '__main__':
    main()