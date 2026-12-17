# SR AI Agent Studio — Streamlit Landing Page

## Files
- `app.py` — Streamlit landing page (Telugu + English)
- `requirements.txt` — Python dependencies
- `assets/` — five original business illustration images

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Upload `app.py`, `requirements.txt`, and the complete `assets` folder to your GitHub repository.
2. In Streamlit Community Cloud, select the repository and set the main file path to `app.py`.
3. Deploy.

## Optional enquiry webhook
The enquiry form works in preview mode without a webhook. To send submissions to n8n:
1. In Streamlit Cloud, open **App settings → Secrets**.
2. Add:
```toml
ENQUIRY_WEBHOOK_URL = "https://YOUR-N8N-HOST/webhook/YOUR-WEBHOOK-PATH"
```
3. Save and reboot the app.

Do not put private API keys or webhook credentials directly in `app.py`.
The five business cards are illustrative sample use cases, not real customer testimonials.
