import base64
import uuid

import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__)
sessions = {}
PORTAL = "https://services.gst.gov.in/services"


@app.get("/")
def home():
    return send_from_directory(app.root_path, "index.html")


@app.get("/api/v1/getCaptcha")
def get_captcha():
    try:
        s = requests.Session()
        s.get(PORTAL + "/searchtp", timeout=20)
        img = s.get(PORTAL + "/captcha", timeout=20)
        img.raise_for_status()
    except requests.RequestException:
        return jsonify(error="Cannot reach GST portal"), 502
    sid = str(uuid.uuid4())
    sessions.clear()  # one user at a time
    sessions[sid] = s
    image = "data:image/png;base64," + base64.b64encode(img.content).decode()
    return jsonify(sessionId=sid, image=image)


@app.post("/api/v1/getGSTDetails")
def get_details():
    data = request.get_json(silent=True) or {}
    s = sessions.pop(data.get("sessionId"), None)
    if s is None:
        return jsonify(error="Session expired"), 400
    try:
        r = s.post(PORTAL + "/api/search/taxpayerDetails",
                   json={"gstin": data.get("GSTIN"), "captcha": data.get("captcha")},
                   timeout=20)
        return jsonify(r.json())
    except (requests.RequestException, ValueError):
        return jsonify(error="GST portal did not reply properly"), 502


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)  # this PC only
