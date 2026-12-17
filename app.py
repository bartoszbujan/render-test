import os
from datetime import datetime, timezone

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    return (
        "<h1>Działa! 🚀</h1>"
        "<p>Aplikacja Flask wdrożona na Renderze.</p>"
        '<p><a href="/health">/health</a> · <a href="/info">/info</a></p>'
    )


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/info")
def info():
    return jsonify(
        time_utc=datetime.now(timezone.utc).isoformat(),
        # Render ustawia te zmienne automatycznie – widać, że deploy pochodzi z GitHuba
        commit=os.environ.get("RENDER_GIT_COMMIT", "local"),
        branch=os.environ.get("RENDER_GIT_BRANCH", "local"),
        service=os.environ.get("RENDER_SERVICE_NAME", "local"),
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
