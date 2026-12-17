# Render test app

Prosta aplikacja Flask do testu wdrożenia na Render.com przez GitHub.

## Uruchomienie lokalnie

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Otwórz http://localhost:5000

## Wdrożenie na Renderze

1. Wrzuć repo na GitHub:
   ```bash
   git init
   git add .
   git commit -m "Pierwszy commit"
   git branch -M main
   git remote add origin https://github.com/TWOJ_LOGIN/render-test.git
   git push -u origin main
   ```
2. Na https://dashboard.render.com: **New → Web Service** → połącz konto GitHub → wybierz repo.
3. Ustawienia:
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance type:** Free
4. Kliknij **Create Web Service**.

## Test auto-deployu

Zmień tekst w `app.py`, zrób `git commit` i `git push` – Render sam wdroży nową wersję.
Endpoint `/info` pokaże hash commita, z którego zbudowano aplikację.
