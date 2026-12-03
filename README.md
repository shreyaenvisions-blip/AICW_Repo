# HerComeback AI — Career Re-entry Companion for Women

An interactive Streamlit prototype based on the HerComeback AI project synopsis.

## Features in this prototype
- Career profile intake
- PDF, DOCX and TXT resume upload / text extraction
- ATS-friendly single-column resume draft with TXT download
- Skill-gap comparison against a small role-skill catalogue
- Course links and suggested career pivots
- Illustrative job cards plus links to live job-search portals
- Mock interview practice and self-review checklist
- Session-based progress tracker

## Technology
Python, Streamlit, Pandas, PyPDF, python-docx. Skill matching in this submission is transparent keyword matching. The synopsis proposes Hugging Face semantic NLP and an LLM; those are future integration points and are not falsely represented as active in this offline-ready prototype.

## Run locally
1. Install Python 3.10 or later.
2. Extract this folder.
3. Open a terminal in this folder and run:

   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

4. Streamlit will show a local address, usually http://localhost:8501.

## Publish a shareable URL (Streamlit Community Cloud)
1. Create a GitHub repository and upload `app.py`, `requirements.txt`, and `README.md`.
2. Sign in to Streamlit Community Cloud using GitHub.
3. Choose **Create app**, select your repository, branch, and `app.py`.
4. Deploy. Copy the generated `https://....streamlit.app` URL for submission.

## Important prototype limitations
- No real sign-up/authentication, database, or permanent profile storage.
- Job cards are sample/demo data, not verified live vacancies. Platform links open general job portals/search pages.
- No automated LLM interview scoring. Mock interview practice is question-led with a self-review checklist.
- Skill matching uses keywords and a small curated catalogue, not a production Hugging Face model.
- Resume text is held in the active Streamlit session. Do not upload sensitive personal information to a public demo.

## Suggested future enhancements
- Add secure authentication and a database (e.g. Supabase / PostgreSQL).
- Integrate Hugging Face Sentence Transformers for semantic similarity.
- Add an LLM API with user consent, server-side secret management and output verification.
- Integrate permitted job APIs / feeds and show source, date and application link.
- Add OCR for scanned resumes, DOCX/PDF export, accessibility testing and privacy controls.

## Academic alignment
The prototype follows the synopsis' proposed Python + Streamlit architecture and demonstrates the main career re-entry workflow. It supports the project's stated focus on SDG 5, SDG 8 and SDG 10.
