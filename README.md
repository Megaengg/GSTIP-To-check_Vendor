# Vendor GST Check

Based on shubham-dube/GST-Verification-API (MIT License). A person types each captcha.

## Run on Windows
1. Install Python from python.org (tick "Add to PATH")
2. pip install -r requirements.txt
3. python app.py
4. Open http://127.0.0.1:5001

## Own API (this PC only)
- GET  /api/v1/getCaptcha
- POST /api/v1/getGSTDetails   {"sessionId": "...", "GSTIN": "...", "captcha": "..."}

Keep the repository private. Do not upload vendor lists or keys.
