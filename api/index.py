import json, os, sys
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from analysis import stats, data  # noqa: E402

ROWS = data.generate()
NUM = ["sessions", "tickets", "tenure", "revenue", "churned"]


def route(path, qs):
    if path.endswith("/summary"):
        return 200, {"rows": len(ROWS), "columns": stats.summary(ROWS, NUM)}
    if path.endswith("/groupby"):
        key = qs.get("by", ["plan"])[0]
        val = qs.get("value", ["churned"])[0]
        if key not in ("plan", "channel") or val not in NUM:
            return 400, {"error": "by must be plan|channel, value one of " + ",".join(NUM)}
        return 200, {"by": key, "value": val, "groups": stats.groupby(ROWS, key, val)}
    if path.endswith("/corr"):
        corr = {c: round(stats.pearson([r[c] for r in ROWS], [r["churned"] for r in ROWS]), 3)
                for c in NUM if c != "churned"}
        slope, icpt = stats.linreg([r["sessions"] for r in ROWS], [r["churned"] for r in ROWS])
        return 200, {"correlation_with_churn": corr,
                     "churn_vs_sessions": {"slope": round(slope, 4), "intercept": round(icpt, 4)},
                     "note": "Synthetic data. Relationships were written into the generator."}
    if path.endswith("/outliers"):
        idx = stats.outliers([r["revenue"] for r in ROWS], 2.5)
        return 200, {"revenue_outlier_ids": [ROWS[i]["id"] for i in idx]}
    return 200, {"endpoints": ["/api/summary", "/api/groupby?by=plan&value=churned", "/api/corr", "/api/outliers"]}


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urlparse(self.path)
        qs = parse_qs(u.query)
        if "ep" in qs:
            code, body = route("/" + qs["ep"][0], qs)
        else:
            code, body = route(u.path, qs)
        out = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)
