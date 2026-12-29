# CyberSafe — Digital Safety & Cybersecurity Awareness Portal

CyberSafe is a complete, beginner-friendly cybersecurity awareness web portal built strictly with **Python**, **Streamlit**, **local JSON file storage**, **bcrypt** password hashing, and **Streamlit Session State**.

It is designed as an educational college project to help students, families, and everyday internet users understand cyber threats, identify scams, inspect sample passwords locally, practice spotting phishing messages, and evaluate their awareness with an interactive quiz.

---

## Features Implemented

1. **Home Page** — Welcome banner, cybersecurity hero artwork (with automatic SVG fallback), curriculum overview counts, feature cards, and quick navigation buttons.
2. **User Registration** — Full name, email, password, and confirmation validation, duplicate email protection, `bcrypt` password hashing (12 rounds), and atomic writes to `data/users.json`.
3. **User Login & Logout** — Verifies credentials via `bcrypt`, manages login state with Streamlit Session State, and clears the active session on sign-out. **No Admin Login, Admin Dashboard, or hardcoded credentials exist.**
4. **Personal User Dashboard (Protected)** — Displays only the signed-in user's name, email, account ID, creation date, session learning progress, completed modules, phishing lab count, and session quiz history chart.
5. **Cyber Threats** — Keyword-searchable educational guide covering Phishing, Malware, Ransomware, Identity Theft, Social Engineering, Online Scams, Data Breaches, and Password Attacks.
6. **Cyber Safety Tips** — Filterable guide across 9 categories (Strong Passwords, 2FA, Safe Browsing, Email Security, Social Media Privacy, Public Wi-Fi, Safe Online Payments, Software Updates, Mobile Security) with a session-only personal checklist.
7. **Scam Awareness** — Explanations, warning signs, and prevention advice for Fake Job Offers, UPI Payment Scams, OTP Scams, Fake Customer Care Scams, Lottery Scams, Shopping Scams, Social Media Scams, and Fake Websites.
8. **Learning Zone** — 7 structured beginner modules with explanations, key points, safety recommendations, Mark as Completed / Undo controls, and progress bar tracking.
9. **Phishing Awareness Lab** — Safe educational simulation containing 6 fictional scenarios (4 suspicious, 2 legitimate) with red-flag checklists, scoring, explanations, and safe action advice.
10. **Password Strength Checker** — Evaluates made-up sample passwords purely in memory for length, character variety, common weak patterns, repeats, and sequences. Input clears on submission; never saved, logged, or transmitted.
11. **Cybersecurity Quiz & Results** — 18 multiple-choice questions shown one at a time with Previous/Next navigation, Submit button, automatic scoring, topic-wise bar chart breakdown, answer review with explanations, and Retake option.
12. **About Us** — Mission, purpose, why cybersecurity awareness matters, educational objectives, and technology scope.
13. **Contact & Feedback** — Validated form with explicit disclosure that feedback is processed only temporarily in the current session and is not saved permanently or sent externally.

---

## Technology Stack

- **Language:** Python 3.9+
- **Web Framework:** Streamlit
- **Storage:** Local JSON file (`data/users.json`) for user accounts; Streamlit Session State for learning progress and quiz results
- **Password Hashing:** `bcrypt`
- **Visual Handling:** Local assets under `assets/images/` with automatic inline SVG fallback cards
- **Hosting & Deployment:** GitHub + Streamlit Community Cloud

Strictly excluded: No SQL, SQLite, MySQL, PostgreSQL, Firebase, Firestore, MongoDB, React, Node.js, Express.js, Flask, external authentication services, or separate backend servers.

---

## Project Structure

```text
CyberSafe/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── data/
│   └── users.json
├── assets/
│   └── images/
│       ├── hero_cybersecurity.jpg
│       ├── cyber_threats.jpg
│       ├── scam_awareness.jpg
│       └── learning_zone.jpg
├── utils/
│   ├── __init__.py
│   ├── auth.py
│   ├── content.py
│   ├── helpers.py
│   └── storage.py
└── tests/
    └── test_cybersafe.py
```

---

## Installation & Running Locally

1. Open a terminal inside the `CyberSafe` folder:
   ```bash
   cd CyberSafe
   ```
2. Create and activate a Python virtual environment:
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Launch the Streamlit application:
   ```bash
   streamlit run app.py
   ```
5. Open the local URL shown in the terminal (typically `http://localhost:8501`).

### Running Automated Tests

```bash
python -m unittest discover -s tests -v
```

*(If `bcrypt` is installed, the test suite runs full live bcrypt hash & verify checks; otherwise it tests registration/login flow with an injected test hasher.)*

---

## Uploading to GitHub

1. Confirm `data/users.json` is listed in `.gitignore` so personal user records are never pushed publicly.
2. Initialize Git and commit your project files:
   ```bash
   git init
   git add .
   git commit -m "Initial CyberSafe Streamlit portal"
   ```
3. Create a new repository on GitHub (for example, `CyberSafe`).
4. Connect and push:
   ```bash
   git branch -M main
   git remote add origin https://github.com/<your-username>/CyberSafe.git
   git push -u origin main
   ```

---

## Deploying to Streamlit Community Cloud

1. Sign in to [share.streamlit.io](https://share.streamlit.io) with your GitHub account.
2. Click **Create app** / **New app**.
3. Select your `CyberSafe` repository, branch `main`, and main file path `app.py`.
4. Click **Deploy**. Streamlit Community Cloud will read `requirements.txt` automatically and start the app.

---

## Important Limitations

### 1. JSON File Storage Limitation
CyberSafe saves registered user accounts in a local file (`data/users.json`). On **Streamlit Community Cloud**, the local container filesystem is **ephemeral**—changes written to local files are **not guaranteed to survive** app restarts, sleeps, redeployments, or container replacements. Do **not** treat local JSON storage as a permanent cloud database.

### 2. Security & Educational Scope
- This is an **educational college project**, not a production-grade authentication or security service.
- Passwords are always hashed with `bcrypt` and never stored in plain text or exposed in the UI.
- Quiz scores, learning module completion, checklist ticks, and phishing lab answers live in **Streamlit Session State** (isolated per signed-in user ID within the current browser session).
- Never enter real bank passwords, card numbers, PINs, or OTPs into any form on this site.
- Feedback submitted on the Contact & Feedback page is only acknowledged temporarily for the current session and is not sent to any organization or saved permanently.
