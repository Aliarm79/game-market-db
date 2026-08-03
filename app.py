#!/usr/bin/env python3
"""GameRank Web — Flask API + frontend dashboard for the 225-game dataset."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flask import Flask, jsonify, request, send_from_directory
import games_db as g

app = Flask(__name__, static_folder='static', static_url_path='')

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/games')
def api_games():
    """List games with optional filters: ?sort=score|time&limit=N&search=term&min_score=N"""
    sort = request.args.get('sort', 'score')
    limit = min(int(request.args.get('limit', 50)), 225)
    search = request.args.get('search', '')
    min_score = request.args.get('min_score', type=int)

    sql = 'SELECT name, metacritic, all_styles FROM games WHERE 1=1'
    args = []
    if search:
        sql += ' AND lower(name) LIKE lower(?)'
        args.append(f'%{search}%')
    if min_score is not None:
        sql += ' AND metacritic >= ?'
        args.append(min_score)
    if sort == 'time':
        sql += ' ORDER BY all_styles DESC'
    else:
        sql += ' ORDER BY metacritic DESC'
    sql += ' LIMIT ?'
    args.append(limit)

    rows = g.run(sql, args)
    return jsonify([dict(r) for r in rows])

@app.route('/api/stats')
def api_stats():
    s = g.stats()
    return jsonify(dict(s))

@app.route('/api/top/<int:n>')
def api_top(n):
    return jsonify([dict(r) for r in g.top(n)])

@app.route('/api/longest/<int:n>')
def api_longest(n):
    return jsonify([dict(r) for r in g.longest(n)])

if __name__ == '__main__':
    g.init()
    if not os.path.exists(g.DB):
        g.seed()
    app.run(host='0.0.0.0', port=8991, debug=False)
