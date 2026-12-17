import os
from threading import Lock

from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

# Zmień tę wartość, zrób commit i push, żeby zobaczyć auto-deploy na Renderze
VERSION = "v1"

counter = 0  # trzymany w pamięci – zeruje się po restarcie/uśpieniu serwisu
lock = Lock()

PAGE = """
<!doctype html>
<html lang="pl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Klikacz</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0; min-height: 100vh; display: grid; place-items: center;
      font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
      background: linear-gradient(135deg, #667eea, #764ba2);
      color: #fff; text-align: center;
    }
    .card {
      background: rgba(255,255,255,.12); backdrop-filter: blur(10px);
      padding: 48px 56px; border-radius: 28px;
      box-shadow: 0 20px 60px rgba(0,0,0,.25);
    }
    h1 { margin: 0 0 8px; font-weight: 600; }
    .sub { opacity: .8; margin-bottom: 24px; }
    #count { font-size: 96px; font-weight: 700; line-height: 1; transition: transform .12s; }
    #count.pop { transform: scale(1.25); }
    button {
      margin-top: 32px; padding: 16px 40px; font-size: 20px; font-weight: 600;
      border: 0; border-radius: 999px; cursor: pointer;
      background: #fff; color: #5b3fa8;
      box-shadow: 0 8px 20px rgba(0,0,0,.2); transition: transform .1s, box-shadow .1s;
    }
    button:hover { transform: translateY(-2px); box-shadow: 0 12px 26px rgba(0,0,0,.25); }
    button:active { transform: translateY(1px) scale(.97); }
    footer { margin-top: 28px; font-size: 13px; opacity: .7; }
    code { background: rgba(0,0,0,.2); padding: 2px 8px; border-radius: 6px; }
  </style>
</head>
<body>
  <div class="card">
    <h1>Klikacz 👆</h1>
    <div class="sub">Wdrożone na Renderze z GitHuba</div>
    <div id="count">{{ count }}</div>
    <button id="btn">Kliknij mnie!</button>
    <footer>
      wersja <code>{{ version }}</code> · commit <code>{{ commit }}</code>
    </footer>
  </div>

  <script>
    const el = document.getElementById("count");
    document.getElementById("btn").addEventListener("click", async () => {
      const r = await fetch("/api/click", { method: "POST" });
      const data = await r.json();
      el.textContent = data.count;
      el.classList.add("pop");
      setTimeout(() => el.classList.remove("pop"), 120);
    });
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    commit = os.environ.get("RENDER_GIT_COMMIT", "local")[:7]
    return render_template_string(PAGE, count=counter, version=VERSION, commit=commit)


@app.route("/api/click", methods=["POST"])
def click():
    global counter
    with lock:
        counter += 1
        return jsonify(count=counter)


@app.route("/health")
def health():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)