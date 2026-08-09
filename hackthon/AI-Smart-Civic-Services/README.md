# AI Smart Civic Services

This project provides a lightweight AI-powered civic complaint management workflow with:

- FastAPI backend for complaint submission and health checks
- Streamlit frontend for citizen/admin/analytics views
- Scikit-learn based category and priority analysis
- Sample data and test scaffolding

## Run locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the API:
   ```bash
   uvicorn backend.main:app --reload
   ```
3. Start the Streamlit app:
   ```bash
   streamlit run frontend/app.py
   ```

## Run tests

```bash
   pytest -q
```
