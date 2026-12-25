"""Bhootu companion server — Python stdlib + SQLite.
Syncs mood/tasks/reminders between web pet, Android overlay and Windows app.
Run: python3 companion/server.py -> http://localhost:8002/health
"""
import json, os, sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
DB = os.environ.get("BHOOTU_DB", os.path.join(os.path.dirname(__file__), "bhootu.db"))
SCHEMA = open(os.path.join(os.path.dirname(__file__), "schema.sql")).read()
def db():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; c.executescript(SCHEMA); return c
def add_task(title):
    c = db(); cur = c.execute("INSERT INTO tasks(title) VALUES(?)", (title,)); c.commit()
    row = dict(c.execute("SELECT * FROM tasks WHERE id=?", (cur.lastrowid,)).fetchone()); c.close(); return row
def list_tasks():
    c = db(); rows = [dict(r) for r in c.execute("SELECT * FROM tasks ORDER BY id")]; c.close(); return rows
def log_mood(mood, score=50):
    c = db(); c.execute("INSERT INTO mood_log(mood,score) VALUES(?,?)", (mood, int(score))); c.commit(); c.close()
    return {"mood": mood, "score": int(score)}
def latest_mood():
    c = db(); r = c.execute("SELECT * FROM mood_log ORDER BY id DESC LIMIT 1").fetchone(); c.close()
    return dict(r) if r else {"mood": "happy", "score": 70}
class Handler(BaseHTTPRequestHandler):
    def _json(self, o, code=200):
        b = json.dumps(o).encode(); self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        p = urlparse(self.path).path
        if p == "/health": self._json({"status": "ok", "service": "bhootu-companion"})
        elif p == "/api/tasks": self._json({"tasks": list_tasks()})
        elif p == "/api/mood": self._json(latest_mood())
        else: self._json({"error": "not found"}, 404)
    def do_POST(self):
        p = urlparse(self.path).path; d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        if p == "/api/tasks": self._json(add_task(d["title"]), 201)
        elif p == "/api/mood": self._json(log_mood(d.get("mood", "happy"), d.get("score", 50)))
        else: self._json({"error": "not found"}, 404)
    def log_message(self, *a): pass
if __name__ == "__main__":
    print("Bhootu companion on http://localhost:8002"); HTTPServer(("0.0.0.0", 8002), Handler).serve_forever()
