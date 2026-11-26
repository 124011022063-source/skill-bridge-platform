# SkillBridge AI — Student Career Readiness

A polished Streamlit app for college students. It retains the project's core features while redesigning the interface for clarity.

## Included
- Overview dashboard with understandable KPI cards and skill chart
- Technical and soft-skill self-assessment (1–5)
- 20 technical skill areas and 10 soft-skill areas
- 20 IT career pathways
- Career-specific skill gap comparison and plain-language explanation
- Priority practice suggestions and a four-week roadmap
- Downloadable student skill report
- Custom responsive CSS and HTML-based interface
- No database, login or API key required

## Run in VS Code (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

If PowerShell blocks activation, run this for the current terminal only, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## GitHub and Streamlit Community Cloud

1. Create a GitHub repository named `SkillBridge-AI`.
2. Upload `app.py`, `requirements.txt`, `README.md`, and the complete `assets` folder.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Choose **Create app**, select your repository and `main` branch.
5. Set the main file path to `app.py`, then deploy.

Keep the `assets` folder in the repository beside `app.py`; the app loads its stylesheet from `assets/style.css`.

## Notes
- Ratings are self-reported, not validated tests.
- Career target levels are illustrative learning guides, not official hiring standards.
- The app uses Streamlit for interactive state and Plotly for charts. Custom HTML/CSS styles the interface. JavaScript is included as an optional enhancement hook; core app behaviour does not depend on custom JavaScript.
- No database is configured. Assessment data is held in Streamlit session state and may reset when the session ends.
