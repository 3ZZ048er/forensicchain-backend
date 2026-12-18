from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import hashlib
import os

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

MAX_BYTES = 50 * 1024 * 1024  # 50 MB demo limit

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "service": "ForensicChain API"})

@app.post("/api/hash")
def hash_file():
    if "file" not in request.files:
        return jsonify({"error": "No file was supplied"}), 400
    file = request.files["file"]
    if not file.filename:
        return jsonify({"error": "Please select a file"}), 400

    digest = hashlib.sha256()
    total = 0
    while True:
        chunk = file.stream.read(1024 * 1024)
        if not chunk:
            break
        total += len(chunk)
        if total > MAX_BYTES:
            return jsonify({"error": "File exceeds the 50 MB demo limit"}), 413
        digest.update(chunk)

    return jsonify({
        "fileName": secure_filename(file.filename),
        "sizeBytes": total,
        "sha256": digest.hexdigest()
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
