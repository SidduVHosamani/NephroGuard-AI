"""Local, synthetic-data-only NephroGuard AI demo. Python 3.10+; no packages."""
import getpass
import json
import os
import secrets
import urllib.request
import urllib.error
import urllib.parse
import webbrowser
import threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer

CASES = {
    "A": "Fictional case A. 2026-07-01: eGFR 75 mL/min/1.73 m2, urine ACR 18 mg/g. 2026-12-01: eGFR 51 mL/min/1.73 m2, urine ACR 64 mg/g.",
    "B": "Fictional case B. 2026-12-01: eGFR 56 mL/min/1.73 m2. Urine ACR not recorded. No prior result.",
    "C": "Fictional case C. 2026-08-01: eGFR 93 mL/min/1.73 m2, urine ACR 55 mg/g. 2026-12-01: eGFR 90 mL/min/1.73 m2, urine ACR 82 mg/g.",
    "D": "Fictional case D. 2026-08-01: eGFR 96 mL/min/1.73 m2, urine ACR 12 mg/g. 2026-12-01: eGFR 97 mL/min/1.73 m2, urine ACR 14 mg/g."
}
TOPICS = {
    "extract": "List the reported dates and exact values with units. Mark missing values explicitly. Do not infer unreported results.",
    "explain": "Explain the observed trends and missing data in plain language. Distinguish observations from uncertainty.",
    "research": "Suggest research validation questions for this fictional case, not individualized clinical recommendations."
}
SYSTEM = ("You are a research-demo assistant working only with fictional data. "
          "Do not diagnose, predict disease, prescribe, recommend treatment or invent values. "
          "Do not infer chronicity from one result. Do not claim that no flags excludes disease. "
          "Use only the supplied report. Be concise. State that findings require clinician review "
          "and this is not validated clinical decision support. Plain text only.")

HTML = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>NephroGuard AI | Live model lab</title><style>
*{box-sizing:border-box}body{margin:0;background:#08131f;color:#eef7fa;font:16px/1.6 system-ui,sans-serif}main{max-width:900px;margin:auto;padding:28px}h1{font-size:36px;margin:0;letter-spacing:-1px}h1 b{color:#50dfc4}h2{font-size:20px}small,.muted{color:#a7bfcc}.panel{background:#112434;border:1px solid #294456;border-radius:16px;margin:16px 0;padding:20px}.warn{background:#332919;border:1px solid #816638;color:#ffe2a9;padding:14px;border-radius:12px}label{display:block;margin-top:12px}select,button{width:100%;padding:12px;margin-top:6px;border:1px solid #456273;border-radius:9px;background:#18384a;color:#fff;font:inherit}button{background:#50dfc4;color:#08131f;font-weight:bold;cursor:pointer}button:disabled{opacity:.5}pre{font:inherit;white-space:pre-wrap;overflow-wrap:anywhere}a{color:#50dfc4}
</style><main><small>BIOMEDICAL RESEARCH / LIVE MODEL INTEGRATION</small><h1>NephroGuard <b>AI</b></h1><p class="muted">Fictional laboratory reports • local secure gateway • live external model</p>
<div class="warn"><strong>Research only.</strong> Only built-in fictional reports are sent to your configured API. External model responses may contain errors. No real patient data, diagnosis, treatment or clinical use.</div>
<section class="panel"><h2>01 / Select fictional case</h2><label for="case">Case</label><select id="case"><option value="A">A — declining filtration</option><option value="B">B — missing ACR</option><option value="C">C — elevated ACR</option><option value="D">D — stable measurements</option></select><pre id="report"></pre><label for="topic">AI task</label><select id="topic"><option value="extract">Extract reported values</option><option value="explain">Explain changes and uncertainty</option><option value="research">Generate research questions</option></select><button id="run">Run live AI analysis</button><small>Each click sends one bounded API request and may incur a charge.</small></section>
<section class="panel"><h2>02 / AI output — unverified</h2><p id="status" role="status">Ready. No API request has been made.</p><pre id="result"></pre><p class="muted">Compare every generated value with the original fictional report. Never use this output for clinical decisions.</p></section><p><a href="/offline">Open original offline dashboard</a></p></main>
<script>
const reports=__REPORTS__, token=__TOKEN__;
const el=id=>document.getElementById(id);
function show(){el('report').textContent=reports[el('case').value];el('result').textContent='';el('status').textContent='Ready.'}
el('case').onchange=show;el('topic').onchange=show;show();
el('run').onclick=async()=>{const b=el('run'),c=el('case'),t=el('topic');b.disabled=c.disabled=t.disabled=true;el('status').textContent='Contacting configured model...';el('result').textContent='';try{const r=await fetch('/api/analyze',{method:'POST',headers:{'Content-Type':'application/json','X-Demo-Token':token},body:JSON.stringify({case:c.value,topic:t.value})});const data=await r.json();if(!r.ok)throw Error(data.error||'Request failed');el('status').textContent='Live API response received. Review before trusting.';el('result').textContent=data.answer;}catch(e){el('status').textContent=e.message;}finally{b.disabled=c.disabled=t.disabled=false;}};
</script></html>"""

TOKEN = secrets.token_urlsafe(32)
PORT = 8765
ORIGIN = "http://127.0.0.1:" + str(PORT)

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def ask(case, topic):
    prompt = CASES[case] + "\nTask: " + TOPICS[topic]
    if PROVIDER == "openai":
        payload = {"model": MODEL, "instructions": SYSTEM, "input": prompt,
                   "max_output_tokens": 1200, "reasoning": {"effort": "none"}, "store": False}
    else:
        payload = {"model": MODEL, "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": prompt}
        ], "max_tokens": 500, "temperature": 0.2, "stream": False}
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json",
                 "Accept": "application/json"}, method="POST")
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as response:
        data = json.loads(response.read(1000000))
    if PROVIDER == "openai":
        answer = "\n".join(part.get("text", "") for item in data.get("output", [])
                           if item.get("type") == "message" for part in item.get("content", [])
                           if part.get("type") == "output_text")
    else:
        answer = data["choices"][0]["message"]["content"]
    if not isinstance(answer, str) or not answer.strip():
        raise ValueError("Empty response")
    return answer[:12000]


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def reply(self, status, body, kind="application/json; charset=utf-8"):
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)
    def reply_json(self, status, obj):
        self.reply(status, json.dumps(obj).encode())
    def valid_host(self):
        return self.headers.get("Host") == "127.0.0.1:" + str(PORT)
    def do_GET(self):
        if not self.valid_host():
            return self.reply_json(403, {"error":"Use the printed local address."})
        if self.path == "/":
            page = HTML.replace("__REPORTS__", json.dumps(CASES)).replace("__TOKEN__", json.dumps(TOKEN))
            page = page.replace("Ready. No API request has been made.", "Provider: " + PROVIDER + " | No API request yet.").replace("Ready.'", "Provider: " + PROVIDER + ". Ready.'")
            if PROVIDER == "offline":
                page = page.replace("Run live AI analysis", "Offline mode - live AI disabled").replace("id=\"run\"", "id=\"run\" disabled")
            return self.reply(200, page.encode(), "text/html; charset=utf-8")
        if self.path == "/offline":
            from pathlib import Path
            try:
                return self.reply(200, (Path(__file__).resolve().parent.parent / "index.html").read_bytes(), "text/html; charset=utf-8")
            except OSError:
                pass
        self.reply_json(404, {"error":"Not found"})
    def do_POST(self):
        if (self.path != "/api/analyze" or not self.valid_host() or
            self.headers.get("Origin") != ORIGIN or self.headers.get("X-Demo-Token") != TOKEN):
            return self.reply_json(403, {"error":"Local demo authorization failed."})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 512:
                raise ValueError()
            obj = json.loads(self.rfile.read(size))
            if set(obj) != {"case", "topic"} or obj["case"] not in CASES or obj["topic"] not in TOPICS:
                raise ValueError()
        except (ValueError, TypeError, KeyError):
            return self.reply_json(400, {"error":"Select a built-in fictional case and task."})
        if PROVIDER == "offline":
            return self.reply_json(503, {"error":"Offline mode. Restart and select an API provider to use live analysis."})
        try:
            self.reply_json(200, {"answer": ask(obj["case"], obj["topic"])})
        except urllib.error.HTTPError as e:
            messages = {401:"HTTP 401: API key rejected or revoked. Use a replacement key.",403:"HTTP 403: Provider denied access. Check grant permissions.",404:"HTTP 404: Model or endpoint unavailable for this key.",429:"HTTP 429: Provider quota or rate limit reached. Check grant credits.",400:"HTTP 400: Provider rejected request; verify model and API format.",402:"HTTP 402: Provider requires credits or payment."}
            self.reply_json(502, {"error": messages.get(e.code, "Provider HTTP error " + str(e.code))})
        except (OSError, ValueError, TypeError, KeyError, IndexError):
            self.reply_json(502, {"error":"No compatible response. Check connection, endpoint, model and provider documentation."})

def load_local_env():
    # Read only known settings; never execute .env as code.
    path = Path(__file__).resolve().parent.parent / ".env"
    if not path.is_file():
        return
    allowed = {"OPENAI_API_KEY", "NVIDIA_API_KEY", "OPENAI_MODEL", "NVIDIA_MODEL", "NEPHRO_PROVIDER"}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        name, sep, value = line.strip().partition("=")
        if sep and name.strip() in allowed:
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
                value = value[1:-1]
            os.environ.setdefault(name.strip(), value)

def main():
    global ENDPOINT, MODEL, KEY, PROVIDER, PORT, ORIGIN
    load_local_env()
    print("NephroGuard AI | Local research demo")
    print("1 - OpenAI GPT-6 Luna")
    print("2 - NVIDIA NIM")
    print("3 - Offline demonstration (no key or internet required)")
    choice = (os.environ.get("NEPHRO_PROVIDER") or input("Choose 1, 2, or 3 [default 3]: ").strip() or "3").lower()
    if choice in ("1", "openai"):
        PROVIDER = "openai"
        ENDPOINT = "https://api.openai.com/v1/responses"
        MODEL = os.environ.get("OPENAI_MODEL", "gpt-6-luna")
        KEY = os.environ.get("OPENAI_API_KEY") or getpass.getpass("Replacement OpenAI key (hidden; Enter for offline): ").strip()
    elif choice in ("2", "nvidia"):
        PROVIDER = "nvidia"
        ENDPOINT = "https://integrate.api.nvidia.com/v1/chat/completions"
        MODEL = os.environ.get("NVIDIA_MODEL", "meta/llama-3.1-8b-instruct")
        KEY = os.environ.get("NVIDIA_API_KEY") or getpass.getpass("Replacement NVIDIA key (hidden; Enter for offline): ").strip()
    elif choice in ("3", "offline"):
        PROVIDER, KEY, MODEL, ENDPOINT = "offline", "", "", ""
    else:
        raise SystemExit("Invalid selection. Restart and choose 1, 2 or 3.")
    if not KEY:
        PROVIDER = "offline"
    server = None
    for candidate in range(8765, 8776):
        try:
            server = HTTPServer(("127.0.0.1", candidate), Handler)
            PORT = candidate
            break
        except OSError:
            continue
    if server is None:
        raise SystemExit("Cannot bind a local port. Close other running demo instances and try again.")
    ORIGIN = "http://127.0.0.1:" + str(PORT)
    url = ORIGIN + ("/offline" if PROVIDER == "offline" else "/")
    print("Provider: " + PROVIDER)
    print("Open " + url + " in Chrome if the browser does not open automatically.")
    print("Keep this window open. Ctrl+C stops the demo.")
    threading.Timer(0.7, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
