import os

from flask import Flask, jsonify
from dotenv import load_dotenv


load_dotenv()

app = Flask(__name__)


@app.get("/api/health")
def health():
    return jsonify(
        {
            "app": os.getenv("APP_NAME", "testcodex"),
            "status": "ok",
            "port": int(os.getenv("PORT", "5000")),
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)