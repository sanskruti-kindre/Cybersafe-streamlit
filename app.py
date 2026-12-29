"""CyberSafe – Digital Safety & Cybersecurity Awareness Portal.


"""

from __future__ import annotations

from typing import Any, Dict, List

import streamlit as st

from utils.auth import (
    authenticate_user,
    get_active_workspace,
    get_current_user,
    init_session_state,
    login_session,
    logout_session,
    register_user,
)
from utils.content import (
    ABOUT_CONTENT,
    CYBER_THREATS,
    LEARNING_MODULES,
    PHISHING_SCENARIOS,
    QUIZ_QUESTIONS,
    SAFETY_TIPS,
    SCAM_AWARENESS,
)
from utils.helpers import (
    build_svg_fallback,
    calculate_learning_progress,
    evaluate_password_strength,
    evaluate_phishing_scenario,
    get_image_path,
    safe_escape,
    score_quiz,
    validate_feedback_input,
)
from utils.storage import ensure_storage_initialized

st.set_page_config(
    page_title="CyberSafe — Digital Safety Portal",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

ensure_storage_initialized()
init_session_state(st.session_state)

PAGES: List[str] = [
    "Home",
    "Personal Dashboard",
    "Cyber Threats",
    "Cyber Safety Tips",
    "Scam Awareness",
    "Learning Zone",
    "Phishing Awareness Lab",
    "Password Strength Checker",
    "Cybersecurity Quiz",
    "About Us",
    "Contact & Feedback",
    "Login",
    "Register",
]


def inject_custom_css() -> None:
    """Apply a clean, responsive dark-navy, electric-blue, and cyan cybersecurity theme."""
    st.markdown(
        """
        <style>
        /* Base dark canvas */
        .stApp {
            background: radial-gradient(circle at 12% 0%, #0E1F3F 0%, #070D19 42%, #050911 100%);
            color: #F1F5F9;
        }
        [data-testid="stHeader"] {
            background: rgba(7, 13, 25, 0.72);
            backdrop-filter: blur(10px);
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #091224 0%, #060B16 100%);
            border-right: 1px solid rgba(56, 189, 248, 0.16);
        }
        /* Typography */
        h1, h2, h3, h4 {
            color: #F8FAFC !important;
            letter-spacing: -0.02em;
        }
        p, li, label, .stMarkdown {
            color: #CBD5E1;
        }
        /* Glassmorphism cards */
        .cs-card {
            background: rgba(13, 23, 42, 0.72);
            border: 1px solid rgba(56, 189, 248, 0.18);
            border-radius: 14px;
            padding: 22px 24px;
            margin-bottom: 16px;
            backdrop-filter: blur(12px);
            box-shadow: 0 10px 28px rgba(0, 0, 0, 0.28);
            height: 100%;
        }
        .cs-card-subtle {
            background: rgba(11, 19, 36, 0.65);
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 12px;
            padding: 18px 20px;
            margin-bottom: 14px;
        }
        .cs-hero {
            background: linear-gradient(135deg, rgba(14, 30, 62, 0.88) 0%, rgba(8, 18, 36, 0.82) 100%);
            border: 1px solid rgba(34, 211, 238, 0.26);
            border-radius: 18px;
            padding: 32px 34px;
            margin-bottom: 24px;
            box-shadow: 0 18px 44px rgba(0, 0, 0, 0.35);
        }
        .cs-kicker {
            color: #22D3EE;
            font-size: 0.82rem;
            font-weight: 600;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            margin-bottom: 8px;
        }
        .cs-hero-title {
            color: #F8FAFC;
            font-size: clamp(1.9rem, 3.6vw, 2.9rem);
            font-weight: 700;
            line-height: 1.15;
            margin: 0 0 12px 0;
        }
        .cs-hero-subtitle {
            color: #CBD5E1;
            font-size: 1.04rem;
            line-height: 1.65;
            max-width: 64ch;
            margin: 0;
        }
        .cs-metric-box {
            background: rgba(15, 27, 50, 0.78);
            border: 1px solid rgba(56, 189, 248, 0.2);
            border-radius: 12px;
            padding: 16px 18px;
            margin-bottom: 10px;
        }
        .cs-metric-label {
            color: #94A3B8;
            font-size: 0.8rem;
            margin-bottom: 4px;
        }
        .cs-metric-val {
            color: #F8FAFC;
            font-size: 1.55rem;
            font-weight: 700;
            font-variant-numeric: tabular-nums;
        }
        .cs-message-box {
            background: rgba(9, 17, 32, 0.92);
            border: 1px solid rgba(34, 211, 238, 0.28);
            border-radius: 12px;
            padding: 20px 22px;
            margin: 12px 0 18px 0;
            font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
            font-size: 0.93rem;
            line-height: 1.6;
            color: #E2E8F0;
        }
        .cs-footer {
            border-top: 1px solid rgba(148, 163, 184, 0.16);
            margin-top: 40px;
            padding: 18px 0 6px 0;
            color: #94A3B8;
            font-size: 0.84rem;
            text-align: center;
        }
        /* Buttons */
        .stButton > button, .stFormSubmitButton > button {
            border-radius: 10px;
            border: 1px solid rgba(34, 211, 238, 0.35);
            background: linear-gradient(135deg, #1D4ED8 0%, #0284C7 100%);
            color: #FFFFFF !important;
            font-weight: 600;
            padding: 0.5rem 1.1rem;
            transition: transform 0.15s ease, opacity 0.15s ease, border-color 0.15s ease;
        }
        .stButton > button:hover, .stFormSubmitButton > button:hover {
            border-color: #22D3EE;
            transform: translateY(-1px);
            opacity: 0.96;
        }
        .stButton > button[kind="secondary"] {
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid rgba(148, 163, 184, 0.3);
            color: #E2E8F0 !important;
        }
        /* Inputs */
        .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] > div {
            background-color: rgba(10, 18, 34, 0.92) !important;
            color: #F8FAFC !important;
            border: 1px solid rgba(148, 163, 184, 0.25) !important;
            border-radius: 10px !important;
        }
        /* Progress bar */
        .stProgress > div > div > div {
            background: linear-gradient(90deg, #2563EB 0%, #22D3EE 100%);
        }
        /* Mobile spacing */
        @media (max-width: 768px) {
            .cs-hero {
                padding: 20px 18px;
            }
            .cs-card {
                padding: 16px 16px;
            }
            .block-container {
                padding-left: 1rem !important;
                padding-right: 1rem !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def navigate_to(page_name: str) -> None:
    if page_name in PAGES:
        st.session_state["active_page"] = page_name
        st.rerun()


def render_image_safe(filename: str, caption: str, fallback_title: str, fallback_subtitle: str) -> None:
    """Display a local image if available, otherwise render a resilient inline SVG card."""
    img_path = get_image_path(filename)
    if img_path is not None:
        try:
            img = str(img_path)
            if filename == "hero_cybersecurity.jpg":
                from PIL import Image
                img = Image.open(img_path).crop((600, 60, 1340, 676))
            st.image(img, caption=caption if caption else None, width="stretch")
            return
        except Exception:
            pass
    st.markdown(build_svg_fallback(fallback_title, fallback_subtitle), unsafe_allow_html=True)


def render_page_header(kicker: str, title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div style="margin-bottom: 18px;">
            <div class="cs-kicker">{safe_escape(kicker)}</div>
            <h1 style="margin: 0 0 8px 0; font-size: clamp(1.7rem, 3vw, 2.3rem);">{safe_escape(title)}</h1>
            <p style="margin: 0; color: #94A3B8; font-size: 1rem; max-width: 72ch; line-height: 1.6;">
                {safe_escape(subtitle)}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar() -> str:
    """Render sidebar navigation and account state cleanly."""
    current_user = get_current_user(st.session_state)

    with st.sidebar:
        st.markdown(
            """
            <div style="padding: 6px 0 14px 0; border-bottom: 1px solid rgba(56,189,248,0.16); margin-bottom: 12px;">
                <div style="font-size: 1.35rem; font-weight: 700; color: #F8FAFC;">🛡️ CyberSafe</div>
                <div style="font-size: 0.8rem; color: #94A3B8; margin-top: 2px;">Digital Safety Awareness Portal</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        nav_items = [
            "Home",
            "Personal Dashboard",
            "Cyber Threats",
            "Cyber Safety Tips",
            "Scam Awareness",
            "Learning Zone",
            "Phishing Awareness Lab",
            "Password Strength Checker",
            "Cybersecurity Quiz",
            "About Us",
            "Contact & Feedback",
        ]
        if not current_user:
            nav_items.extend(["Login", "Register"])

        active_page = st.session_state.get("active_page", "Home")
        if active_page not in nav_items:
            active_page = "Home"

        selected = st.radio(
            "Navigation",
            options=nav_items,
            index=nav_items.index(active_page),
            label_visibility="collapsed",
        )
        if selected != st.session_state.get("active_page"):
            st.session_state["active_page"] = selected
            st.rerun()

        st.markdown("<hr style='border-color: rgba(148,163,184,0.18); margin: 16px 0;'>", unsafe_allow_html=True)

        if current_user:
            st.markdown(
                f"""
                <div class="cs-card-subtle" style="padding: 12px 14px;">
                    <div style="font-size: 0.76rem; color: #22D3EE; font-weight: 600;">Signed in</div>
                    <div style="font-size: 0.96rem; color: #F8FAFC; font-weight: 600; margin-top: 2px;">{safe_escape(current_user['full_name'])}</div>
                    <div style="font-size: 0.8rem; color: #94A3B8; word-break: break-all;">{safe_escape(current_user['email'])}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Sign Out", width="stretch", key="sidebar_logout_btn"):
                logout_session(st.session_state)
                st.rerun()
        else:
            st.caption("Sign in to unlock your personal progress dashboard for this session.")
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Login", width="stretch", key="sidebar_login_btn"):
                    navigate_to("Login")
            with c2:
                if st.button("Register", width="stretch", type="secondary", key="sidebar_reg_btn"):
                    navigate_to("Register")

    return st.session_state.get("active_page", "Home")


# ---------------------------------------------------------------------------
# A. Home Page
# ---------------------------------------------------------------------------
def page_home() -> None:
    current_user = get_current_user(st.session_state)

    col_text, col_img = st.columns([1.18, 1.0], gap="large")
    with col_text:
        st.markdown(
            """
            <div class="cs-hero">
                <div class="cs-kicker">Digital Safety &amp; Cybersecurity Awareness</div>
                <div class="cs-hero-title">Build smarter habits to stay safe online.</div>
                <p class="cs-hero-subtitle">
                    Welcome to <strong>CyberSafe</strong>—a beginner-friendly portal designed to help you understand
                    real-world cyber threats, recognize online scams, strengthen passwords, and test your knowledge safely.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        btn_cols = st.columns(3)
        if current_user:
            with btn_cols[0]:
                if st.button("Open Dashboard", width="stretch", key="home_dash"):
                    navigate_to("Personal Dashboard")
            with btn_cols[1]:
                if st.button("Learning Zone", width="stretch", type="secondary", key="home_learn_u"):
                    navigate_to("Learning Zone")
            with btn_cols[2]:
                if st.button("Take Quiz", width="stretch", type="secondary", key="home_quiz_u"):
                    navigate_to("Cybersecurity Quiz")
        else:
            with btn_cols[0]:
                if st.button("Create Account", width="stretch", key="home_reg"):
                    navigate_to("Register")
            with btn_cols[1]:
                if st.button("Sign In", width="stretch", type="secondary", key="home_login"):
                    navigate_to("Login")
            with btn_cols[2]:
                if st.button("Start Learning", width="stretch", type="secondary", key="home_learn"):
                    navigate_to("Learning Zone")

    with col_img:
        render_image_safe(
            "hero_cybersecurity.jpg",
            "",
            "CyberSafe Protection Shield",
            "Learn defensive cybersecurity habits safely",
        )

    # Summary counts (factual counts of portal curriculum)
    m1, m2, m3, m4 = st.columns(4)
    metrics = [
        ("Cyber Threats Covered", str(len(CYBER_THREATS))),
        ("Scam Guides", str(len(SCAM_AWARENESS))),
        ("Learning Modules", str(len(LEARNING_MODULES))),
        ("Quiz Questions", str(len(QUIZ_QUESTIONS))),
    ]
    for col, (label, val) in zip((m1, m2, m3, m4), metrics):
        with col:
            st.markdown(
                f"""
                <div class="cs-metric-box">
                    <div class="cs-metric-label">{safe_escape(label)}</div>
                    <div class="cs-metric-val">{safe_escape(val)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("### Explore CyberSafe")
    features = [
        ("Cyber Threats", "Plain-language breakdowns of phishing, malware, ransomware, identity theft, and password attacks.", "Cyber Threats", "feat_threats"),
        ("Scam Awareness", "Warning signs and prevention steps for UPI, OTP, fake job, customer care, lottery, and shopping scams.", "Scam Awareness", "feat_scams"),
        ("Learning Zone", "Seven structured modules with key takeaways and session progress tracking.", "Learning Zone", "feat_learn"),
        ("Phishing Lab", "Inspect safe educational messages and practice spotting red flags without real risk.", "Phishing Awareness Lab", "feat_lab"),
        ("Password Checker", "Test sample passwords locally in memory with instant strength scoring and tips.", "Password Strength Checker", "feat_pw"),
        ("Cybersecurity Quiz", "An 18-question interactive assessment with topic feedback and explanations.", "Cybersecurity Quiz", "feat_quiz"),
    ]
    for row_start in (0, 3):
        cols = st.columns(3, gap="medium")
        for col, (title, desc, target, key) in zip(cols, features[row_start : row_start + 3]):
            with col:
                st.markdown(
                    f"""
                    <div class="cs-card">
                        <h4 style="margin: 0 0 8px 0;">{safe_escape(title)}</h4>
                        <p style="margin: 0; font-size: 0.92rem; line-height: 1.55;">{safe_escape(desc)}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(f"Open {title}", key=key, width="stretch", type="secondary"):
                    navigate_to(target)

    st.info(
        "Privacy Note: CyberSafe is an educational portal. Never enter real banking PINs, OTPs, "
        "or primary email passwords into any testing form. Sample password checks run purely in memory and are never saved."
    )


# ---------------------------------------------------------------------------
# B. User Registration
# ---------------------------------------------------------------------------
def page_register() -> None:
    render_page_header(
        "Account Registration",
        "Create your CyberSafe account",
        "Register to track your learning progress and quiz attempts inside your personal dashboard during your session. Passwords are hashed securely using bcrypt.",
    )
    current_user = get_current_user(st.session_state)
    if current_user:
        st.success(f"You are already signed in as {current_user['full_name']} ({current_user['email']}).")
        if st.button("Go to Personal Dashboard", key="reg_already_dash"):
            navigate_to("Personal Dashboard")
        return

    col_form, col_info = st.columns([1.2, 1.0], gap="large")
    with col_form:
        with st.form("register_form", clear_on_submit=False):
            full_name = st.text_input("Full Name", placeholder="Enter your full name")
            email = st.text_input("Email Address", placeholder="you@example.com")
            password = st.text_input(
                "Password",
                type="password",
                placeholder="At least 8 characters with letters and numbers",
            )
            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Re-enter your password",
            )
            submitted = st.form_submit_button("Create Account", width="stretch")

            if submitted:
                ok, message, _ = register_user(full_name, email, password, confirm_password)
                if ok:
                    st.success(message)
                    st.session_state["last_auth_notice"] = "Account created! Please sign in with your email and password."
                else:
                    st.error(message)

        if st.button("Already registered? Go to Login", type="secondary", key="reg_to_login"):
            navigate_to("Login")

    with col_info:
        st.markdown(
            """
            <div class="cs-card">
                <h4 style="margin-top: 0;">How your account data is handled</h4>
                <ul style="font-size: 0.92rem; line-height: 1.7; padding-left: 18px;">
                    <li>Passwords are never saved as plain text—each password is hashed with <strong>bcrypt</strong>.</li>
                    <li>Duplicate email registrations are blocked automatically.</li>
                    <li>Password hashes are never displayed in the interface.</li>
                    <li>This educational project stores accounts locally in <code>data/users.json</code>.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.warning(
            "Deployment Limitation: Local JSON storage does not guarantee persistence across restarts or redeployments on Streamlit Community Cloud."
        )


# ---------------------------------------------------------------------------
# C. User Login & Logout
# ---------------------------------------------------------------------------
def page_login() -> None:
    render_page_header(
        "Member Access",
        "Sign in to CyberSafe",
        "Log in with your registered email and password to access your private Personal Dashboard and session learning summary.",
    )
    current_user = get_current_user(st.session_state)
    if current_user:
        st.success(f"Currently signed in as {current_user['full_name']}.")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("Open Personal Dashboard", width="stretch", key="login_dash"):
                navigate_to("Personal Dashboard")
        with c2:
            if st.button("Sign Out", width="stretch", type="secondary", key="login_logout"):
                logout_session(st.session_state)
                st.rerun()
        return

    notice = st.session_state.get("last_auth_notice")
    if notice:
        st.info(notice)
        st.session_state["last_auth_notice"] = None

    col_form, col_info = st.columns([1.2, 1.0], gap="large")
    with col_form:
        with st.form("login_form", clear_on_submit=False):
            email = st.text_input("Email Address", placeholder="you@example.com")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submitted = st.form_submit_button("Sign In", width="stretch")

            if submitted:
                ok, message, safe_user = authenticate_user(email, password)
                if ok and safe_user:
                    login_session(st.session_state, safe_user)
                    st.session_state["active_page"] = "Personal Dashboard"
                    st.rerun()
                else:
                    st.error(message)

        if st.button("Need an account? Register here", type="secondary", key="login_to_reg"):
            navigate_to("Register")

    with col_info:
        st.markdown(
            """
            <div class="cs-card">
                <h4 style="margin-top: 0;">Protected Personal Space</h4>
                <p style="font-size: 0.92rem; line-height: 1.65;">
                    Once signed in, your dashboard displays only your own account details, completed learning modules,
                    and quiz attempts for the current session. CyberSafe has no admin login or public user directory.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ---------------------------------------------------------------------------
# D. Personal User Dashboard (Protected)
# ---------------------------------------------------------------------------
def page_dashboard() -> None:
    current_user = get_current_user(st.session_state)
    if not current_user:
        render_page_header(
            "Protected Page",
            "Personal Dashboard",
            "Please sign in to view your personal account summary, completed learning modules, and quiz results.",
        )
        st.warning("Authentication required: you must be logged in to access your Personal Dashboard.")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("Sign In", width="stretch", key="dash_login_cta"):
                navigate_to("Login")
        with c2:
            if st.button("Create Account", width="stretch", type="secondary", key="dash_reg_cta"):
                navigate_to("Register")
        return

    workspace = get_active_workspace(st.session_state)
    progress = calculate_learning_progress(workspace["completed_modules"], LEARNING_MODULES)
    attempts = workspace["quiz_attempts"]
    latest_attempt = attempts[-1] if attempts else None
    phishing_done = len(workspace["phishing_results"])

    render_page_header(
        "Personal Dashboard",
        f"Welcome, {current_user['full_name']}",
        "Your private overview for the current browser session. Only your own account information and activity are visible here.",
    )

    m1, m2, m3, m4 = st.columns(4)
    kpis = [
        ("Modules Completed", f"{progress['completed_count']} / {progress['total_count']}"),
        ("Learning Progress", f"{progress['percentage']}%"),
        ("Quiz Attempts (Session)", str(len(attempts))),
        ("Latest Quiz Score", f"{latest_attempt['score_percent']}%" if latest_attempt else "Not attempted"),
    ]
    for col, (label, val) in zip((m1, m2, m3, m4), kpis):
        with col:
            st.markdown(
                f"""
                <div class="cs-metric-box">
                    <div class="cs-metric-label">{safe_escape(label)}</div>
                    <div class="cs-metric-val">{safe_escape(val)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.progress(progress["percentage"] / 100)

    left, right = st.columns([1.05, 1.0], gap="large")
    with left:
        st.markdown(
            f"""
            <div class="cs-card">
                <h4 style="margin-top: 0;">Account Information</h4>
                <p style="margin: 6px 0;"><strong>Full Name:</strong> {safe_escape(current_user['full_name'])}</p>
                <p style="margin: 6px 0;"><strong>Email Address:</strong> {safe_escape(current_user['email'])}</p>
                <p style="margin: 6px 0;"><strong>Account ID:</strong> <code>{safe_escape(current_user['user_id'])}</code></p>
                <p style="margin: 6px 0;"><strong>Created:</strong> {safe_escape(current_user['created_at'])}</p>
                <p style="margin: 12px 0 0 0; font-size: 0.85rem; color: #94A3B8;">
                    Phishing Lab scenarios practiced this session: {phishing_done} / {len(PHISHING_SCENARIOS)}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("#### Completed Learning Modules (Current Session)")
        completed_mods = [m for m in LEARNING_MODULES if m["id"] in progress["completed_set"]]
        if completed_mods:
            for mod in completed_mods:
                st.markdown(
                    f"""
                    <div class="cs-card-subtle" style="padding: 12px 14px; margin-bottom: 8px;">
                        <strong style="color: #22D3EE;">✓ Module {safe_escape(mod['number'])}:</strong>
                        <span style="color: #F8FAFC;"> {safe_escape(mod['title'])}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.info("You have not marked any modules complete yet during this session.")
            if st.button("Open Learning Zone", key="dash_open_learn"):
                navigate_to("Learning Zone")

    with right:
        st.markdown("#### Quiz History (Current Session)")
        if attempts:
            chart_data = {
                f"Attempt {i + 1}": item["score_percent"]
                for i, item in enumerate(attempts)
            }
            st.bar_chart(chart_data, color="#22D3EE")
            st.markdown(
                f"""
                <div class="cs-card-subtle">
                    <div style="font-size: 0.85rem; color: #22D3EE; font-weight: 600;">Latest Attempt Summary</div>
                    <p style="margin: 6px 0;">
                        Score: <strong>{latest_attempt['score_percent']}%</strong>
                        ({latest_attempt['correct']} correct · {latest_attempt['incorrect']} incorrect · {latest_attempt['unanswered']} unanswered)
                    </p>
                    <p style="margin: 0; font-size: 0.9rem; color: #CBD5E1;">{safe_escape(latest_attempt['performance_message'])}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.info("No quiz attempts recorded in this session yet.")

        q_col1, q_col2 = st.columns(2)
        with q_col1:
            if st.button("Take / Retake Quiz", width="stretch", key="dash_quiz_btn"):
                navigate_to("Cybersecurity Quiz")
        with q_col2:
            if st.button("Practice Phishing Lab", width="stretch", type="secondary", key="dash_lab_btn"):
                navigate_to("Phishing Awareness Lab")


# ---------------------------------------------------------------------------
# E. Cyber Threats
# ---------------------------------------------------------------------------
def page_cyber_threats() -> None:
    render_page_header(
        "Threat Guide",
        "Common Cyber Threats",
        "Understand how modern digital threats operate, the warning signs to notice early, potential risks, and defensive prevention habits.",
    )
    render_image_safe(
        "cyber_threats.jpg",
        "",
        "Cyber Threat Defense",
        "Understanding threats is the first layer of prevention",
    )

    query = st.text_input("Filter threats by keyword", placeholder="Search phishing, ransomware, OTP, Wi-Fi...")
    filtered = [
        t
        for t in CYBER_THREATS
        if not query.strip()
        or query.strip().lower() in t["title"].lower()
        or query.strip().lower() in t["summary"].lower()
        or query.strip().lower() in t["explanation"].lower()
    ]
    if not filtered:
        st.info("No threats matched your search keyword. Try clearing the search box.")
        return

    for idx, threat in enumerate(filtered):
        with st.expander(f"{threat['title']} — {threat['summary']}", expanded=(idx == 0)):
            st.markdown(f"**What it is:** {threat['explanation']}")
            c1, c2, c3 = st.columns(3, gap="medium")
            with c1:
                st.markdown("**Warning Signs**")
                for item in threat["warning_signs"]:
                    st.markdown(f"- {item}")
            with c2:
                st.markdown("**Possible Risks**")
                for item in threat["risks"]:
                    st.markdown(f"- {item}")
            with c3:
                st.markdown("**Prevention Tips**")
                for item in threat["prevention"]:
                    st.markdown(f"- {item}")


# ---------------------------------------------------------------------------
# F. Cyber Safety Tips
# ---------------------------------------------------------------------------
def page_safety_tips() -> None:
    render_page_header(
        "Daily Security Hygiene",
        "Cyber Safety Tips",
        "Practical defensive habits you can apply immediately across passwords, devices, social media, email, and online payments.",
    )
    workspace = get_active_workspace(st.session_state)
    checklist: Dict[str, bool] = workspace["safety_checklist"]

    categories = ["All Categories"] + [item["category"] for item in SAFETY_TIPS]
    selected_cat = st.selectbox("Filter by topic", options=categories)

    visible_groups = (
        SAFETY_TIPS if selected_cat == "All Categories" else [t for t in SAFETY_TIPS if t["category"] == selected_cat]
    )

    total_tips = sum(len(group["tips"]) for group in SAFETY_TIPS)
    checked_count = sum(1 for v in checklist.values() if v)
    st.caption(f"Personal session checklist: {checked_count} of {total_tips} safety habits checked off.")

    for row_start in range(0, len(visible_groups), 2):
        cols = st.columns(2, gap="medium")
        for col, group in zip(cols, visible_groups[row_start : row_start + 2]):
            with col:
                st.markdown(
                    f"""
                    <div class="cs-card" style="padding-bottom: 12px;">
                        <h4 style="margin: 0 0 4px 0; color: #22D3EE !important;">{safe_escape(group['category'])}</h4>
                        <p style="margin: 0; font-size: 0.9rem; color: #94A3B8;">{safe_escape(group['summary'])}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                for idx, tip in enumerate(group["tips"]):
                    tip_key = f"{group['id']}_{idx}"
                    val = st.checkbox(
                        tip,
                        value=bool(checklist.get(tip_key, False)),
                        key=f"chk_{tip_key}",
                    )
                    checklist[tip_key] = val


# ---------------------------------------------------------------------------
# G. Scam Awareness
# ---------------------------------------------------------------------------
def page_scam_awareness() -> None:
    render_page_header(
        "Fraud Prevention",
        "Scam Awareness",
        "Learn how common online and payment scams operate so you can recognize manipulation early and stop losses before they happen.",
    )
    render_image_safe(
        "scam_awareness.jpg",
        "",
        "Scam Awareness & Fraud Inspection",
        "Spot warning signs across calls, links, and payment requests",
    )

    for row_start in range(0, len(SCAM_AWARENESS), 2):
        cols = st.columns(2, gap="medium")
        for col, scam in zip(cols, SCAM_AWARENESS[row_start : row_start + 2]):
            with col:
                signs_html = "".join(f"<li>{safe_escape(s)}</li>" for s in scam["warning_signs"])
                prev_html = "".join(f"<li>{safe_escape(p)}</li>" for p in scam["prevention"])
                st.markdown(
                    f"""
                    <div class="cs-card">
                        <h3 style="margin: 0 0 8px 0; font-size: 1.25rem;">{safe_escape(scam['title'])}</h3>
                        <p style="font-size: 0.92rem; line-height: 1.55; margin-bottom: 12px;">
                            {safe_escape(scam['how_it_works'])}
                        </p>
                        <div style="font-size: 0.85rem; color: #F59E0B; font-weight: 600; margin-bottom: 4px;">Warning Signs</div>
                        <ul style="font-size: 0.88rem; line-height: 1.55; padding-left: 18px; margin-bottom: 12px;">{signs_html}</ul>
                        <div style="font-size: 0.85rem; color: #22D3EE; font-weight: 600; margin-bottom: 4px;">How to Stay Safe</div>
                        <ul style="font-size: 0.88rem; line-height: 1.55; padding-left: 18px; margin-bottom: 0;">{prev_html}</ul>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


# ---------------------------------------------------------------------------
# H. Learning Zone
# ---------------------------------------------------------------------------
def page_learning_zone() -> None:
    render_page_header(
        "Guided Curriculum",
        "Learning Zone",
        "Work through seven beginner-friendly cybersecurity modules at your own pace and mark each module completed to track your session progress.",
    )
    render_image_safe(
        "learning_zone.jpg",
        "",
        "CyberSafe Learning Zone",
        "Structured modules for building digital confidence",
    )

    workspace = get_active_workspace(st.session_state)
    completed: List[str] = workspace["completed_modules"]
    progress = calculate_learning_progress(completed, LEARNING_MODULES)

    st.markdown(
        f"**Session Progress:** {progress['completed_count']} of {progress['total_count']} modules completed (**{progress['percentage']}%**)"
    )
    st.progress(progress["percentage"] / 100)

    if not get_current_user(st.session_state):
        st.caption("Tip: Sign in to view your learning progress inside your Personal Dashboard during this session.")

    if progress["next_module"]:
        st.caption(f"Recommended next: Module {progress['next_module']['number']} — {progress['next_module']['title']}")
    else:
        st.success("Great work! You have completed all 7 learning modules in this session.")

    for mod in LEARNING_MODULES:
        is_done = mod["id"] in progress["completed_set"]
        status_label = "Completed" if is_done else "Not started"
        with st.expander(
            f"Module {mod['number']}: {mod['title']}  ·  {mod['duration']}  ·  {status_label}",
            expanded=(progress["next_module"] is not None and progress["next_module"]["id"] == mod["id"]),
        ):
            st.markdown(f"**Summary:** {mod['summary']}")
            st.markdown(mod["explanation"])

            c1, c2 = st.columns(2, gap="medium")
            with c1:
                st.markdown("**Important Points**")
                for pt in mod["key_points"]:
                    st.markdown(f"- {pt}")
            with c2:
                st.markdown("**Safety Recommendations**")
                for rec in mod["recommendations"]:
                    st.markdown(f"- {rec}")

            btn_label = "Undo Completion" if is_done else "Mark as Completed"
            if st.button(btn_label, key=f"mod_btn_{mod['id']}", type="secondary" if is_done else "primary"):
                if is_done:
                    workspace["completed_modules"] = [mid for mid in completed if mid != mod["id"]]
                else:
                    if mod["id"] not in completed:
                        completed.append(mod["id"])
                st.rerun()


# ---------------------------------------------------------------------------
# I. Phishing Awareness Lab
# ---------------------------------------------------------------------------
def page_phishing_lab() -> None:
    render_page_header(
        "Safe Interactive Simulation",
        "Phishing Awareness Lab",
        "Inspect realistic educational sample messages, decide whether each looks suspicious or legitimate, and identify warning signs. No real emails are sent and no credentials are collected.",
    )
    st.info(
        "Educational Simulation Only: All messages below are safe fictional examples with non-working '.example' addresses. "
        "Never enter real personal passwords or banking info."
    )

    workspace = get_active_workspace(st.session_state)
    lab_results: Dict[str, Dict[str, Any]] = workspace["phishing_results"]

    titles = [f"{i + 1}. {s['title']} ({s['channel']})" for i, s in enumerate(PHISHING_SCENARIOS)]
    chosen_label = st.selectbox("Choose a sample scenario", options=titles)
    scn_idx = titles.index(chosen_label)
    scenario = PHISHING_SCENARIOS[scn_idx]

    st.caption(f"Scenarios checked this session: {len(lab_results)} / {len(PHISHING_SCENARIOS)}")

    st.markdown(
        f"""
        <div class="cs-message-box">
            <div style="color: #22D3EE; font-size: 0.78rem; font-weight: 700; margin-bottom: 8px;">
                [EDUCATIONAL SAMPLE · {safe_escape(scenario['channel'])}]
            </div>
            <div><strong>From:</strong> {safe_escape(scenario['sender'])}</div>
            <div><strong>Subject:</strong> {safe_escape(scenario['subject'])}</div>
            <hr style="border-color: rgba(148,163,184,0.2); margin: 10px 0;">
            <div>{safe_escape(scenario['body'])}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form(f"phishing_form_{scenario['id']}"):
        verdict = st.radio(
            "What is your assessment of this message?",
            options=["Suspicious / Phishing", "Likely Legitimate"],
            horizontal=True,
        )
        selected_flags = st.multiselect(
            "Select any suspicious warning signs you spotted (leave blank if none):",
            options=scenario["available_flags"],
        )
        check_btn = st.form_submit_button("Check My Answer", width="stretch")

        if check_btn:
            result = evaluate_phishing_scenario(scenario, verdict, selected_flags)
            lab_results[scenario["id"]] = result

    if scenario["id"] in lab_results:
        res = lab_results[scenario["id"]]
        if res["verdict_correct"]:
            st.success(
                f"Correct assessment! Expected verdict: **{res['expected_verdict']}** · Analysis score: **{res['accuracy']}%**"
            )
        else:
            st.error(
                f"Not quite. Expected verdict: **{res['expected_verdict']}** · Analysis score: **{res['accuracy']}%**"
            )

        st.markdown(f"**Educational Explanation:** {res['explanation']}")
        st.markdown(f"**Recommended Safe Action:** {res['safe_action']}")

        if scenario["is_phishing"]:
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("**Warning signs you caught**")
                if res["caught_flags"]:
                    for item in res["caught_flags"]:
                        st.markdown(f"- ✓ {item}")
                else:
                    st.caption("None selected correctly yet.")
            with c2:
                st.markdown("**Warning signs missed**")
                if res["missed_flags"]:
                    for item in res["missed_flags"]:
                        st.markdown(f"- {item}")
                else:
                    st.caption("You caught every key warning sign!")
        elif res["extra_flags"]:
            st.markdown("**Note on selected flags:** " + ", ".join(res["extra_flags"]))


# ---------------------------------------------------------------------------
# J. Password Strength Checker
# ---------------------------------------------------------------------------
def page_password_checker() -> None:
    render_page_header(
        "Local Evaluation Tool",
        "Password Strength Checker",
        "Inspect how length, character variety, and predictable patterns affect a sample password's resistance to guessing.",
    )
    st.warning(
        "Privacy & Security Notice: Use ONLY a made-up sample password. Your input is evaluated strictly in memory, "
        "is never saved, logged, or transmitted, and no automated tool can guarantee a password is completely secure."
    )

    if "pw_checker_result" not in st.session_state:
        st.session_state["pw_checker_result"] = None

    with st.form("pw_check_form", clear_on_submit=True):
        sample_pw = st.text_input(
            "Enter a sample password to test (input clears automatically after checking)",
            type="password",
            placeholder="Type a made-up sample password...",
        )
        c_btn1, c_btn2 = st.columns([2, 1])
        with c_btn1:
            checked = st.form_submit_button("Check Strength", width="stretch")
        with c_btn2:
            cleared = st.form_submit_button("Clear Result", width="stretch")

        if checked:
            st.session_state["pw_checker_result"] = evaluate_password_strength(sample_pw)
        elif cleared:
            st.session_state["pw_checker_result"] = None

    result = st.session_state.get("pw_checker_result")
    if result:
        st.markdown(
            f"""
            <div class="cs-card">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
                    <div>
                        <div style="font-size: 0.8rem; color: #94A3B8;">Estimated Strength (Sample Only)</div>
                        <div style="font-size: 1.6rem; font-weight: 700; color: {result['color']};">{safe_escape(result['label'])}</div>
                    </div>
                    <div style="font-size: 1.9rem; font-weight: 700; color: #F8FAFC; font-variant-numeric: tabular-nums;">
                        {result['score']} / 100
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.progress(result["score"] / 100)

        checks = result["checks"]
        check_labels = [
            ("At least 8 characters", checks["length_8"]),
            ("12+ characters (recommended)", checks["length_12"]),
            ("Lowercase letters (a–z)", checks["lowercase"]),
            ("Uppercase letters (A–Z)", checks["uppercase"]),
            ("Numbers (0–9)", checks["digit"]),
            ("Special symbols (!@#...)", checks["symbol"]),
            ("No common weak words/patterns", checks["no_common_pattern"]),
            ("No repeated triples or sequences", checks["no_repeats_or_seq"]),
        ]
        c1, c2 = st.columns(2)
        for i, (label, passed) in enumerate(check_labels):
            target_col = c1 if i < 4 else c2
            with target_col:
                prefix = "✓" if passed else "✗"
                color = "#10B981" if passed else "#F87171"
                st.markdown(
                    f"<div style='padding: 4px 0; color: {color}; font-size: 0.93rem;'><strong>{prefix}</strong> {safe_escape(label)}</div>",
                    unsafe_allow_html=True,
                )

        st.markdown("#### Suggestions to Improve")
        for suggestion in result["suggestions"]:
            st.markdown(f"- {suggestion}")

        st.caption(result["disclaimer"])


# ---------------------------------------------------------------------------
# K. Cybersecurity Quiz & L. Quiz Results
# ---------------------------------------------------------------------------
def page_quiz() -> None:
    render_page_header(
        "Interactive Assessment",
        "Cybersecurity Awareness Quiz",
        f"Answer {len(QUIZ_QUESTIONS)} multiple-choice questions covering phishing, passwords, online payments, privacy, and safe browsing. One question at a time.",
    )
    workspace = get_active_workspace(st.session_state)
    quiz_state: Dict[str, Any] = workspace["quiz_state"]

    total = len(QUIZ_QUESTIONS)

    # Results view (L)
    if quiz_state.get("submitted") and quiz_state.get("latest_result"):
        res = quiz_state["latest_result"]
        st.markdown("### Quiz Results")

        m1, m2, m3, m4 = st.columns(4)
        cards = [
            ("Total Questions", str(res["total_questions"])),
            ("Correct Answers", str(res["correct"])),
            ("Incorrect / Unanswered", f"{res['incorrect']} / {res['unanswered']}"),
            ("Final Score", f"{res['score_percent']}%"),
        ]
        for col, (label, val) in zip((m1, m2, m3, m4), cards):
            with col:
                st.markdown(
                    f"""
                    <div class="cs-metric-box">
                        <div class="cs-metric-label">{safe_escape(label)}</div>
                        <div class="cs-metric-val">{safe_escape(val)}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.progress(res["score_percent"] / 100)
        st.success(res["performance_message"])

        st.markdown("#### Topic-Wise Breakdown")
        topic_chart = {item["topic"]: item["percentage"] for item in res["topic_breakdown"]}
        st.bar_chart(topic_chart, color="#22D3EE")

        cols_t = st.columns(2)
        for i, item in enumerate(res["topic_breakdown"]):
            with cols_t[i % 2]:
                st.markdown(
                    f"""
                    <div class="cs-card-subtle" style="padding: 12px 14px; margin-bottom: 8px; display:flex; justify-content:space-between;">
                        <span style="color: #F8FAFC; font-weight: 600;">{safe_escape(item['topic'])}</span>
                        <span style="color: #22D3EE; font-variant-numeric: tabular-nums;">{item['correct']}/{item['total']} ({item['percentage']}%)</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        if st.button("Retake Quiz", key="quiz_retake_top"):
            quiz_state["index"] = 0
            quiz_state["answers"] = {}
            quiz_state["submitted"] = False
            quiz_state["latest_result"] = None
            st.rerun()

        st.markdown("#### Answer Review & Explanations")
        for item in res["review"]:
            tag = "✓ Correct" if item["is_correct"] else f"✗ {item['status']}"
            with st.expander(f"Q{item['index'] + 1} · {item['topic']} · {tag}"):
                st.markdown(f"**{item['question']}**")
                st.markdown(f"- Your answer: `{item['chosen_text']}`")
                st.markdown(f"- Correct answer: **{item['correct_text']}**")
                st.info(item["explanation"])
        return

    # One-question-at-a-time quiz view (K)
    idx = max(0, min(total - 1, int(quiz_state.get("index", 0))))
    quiz_state["index"] = idx
    answers: Dict[int, int] = quiz_state["answers"]
    question = QUIZ_QUESTIONS[idx]

    answered_count = len(answers)
    st.markdown(f"**Question {idx + 1} of {total}**  ·  Topic: *{question['topic']}*  ·  Answered: {answered_count}/{total}")
    st.progress((idx + 1) / total)

    st.markdown(
        f"""
        <div class="cs-card">
            <div style="font-size: 0.8rem; color: #22D3EE; font-weight: 600; margin-bottom: 8px;">{safe_escape(question['topic'])}</div>
            <h3 style="margin: 0; font-size: 1.25rem; line-height: 1.45;">{safe_escape(question['question'])}</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )

    existing_choice = answers.get(idx)
    selected_option = st.radio(
        "Select your answer:",
        options=list(range(len(question["options"]))),
        format_func=lambda opt_i: question["options"][opt_i],
        index=existing_choice if existing_choice is not None else None,
        key=f"quiz_radio_{idx}",
    )
    if selected_option is not None:
        answers[idx] = int(selected_option)

    nav1, nav2, nav3 = st.columns([1, 1, 1.2])
    with nav1:
        if st.button("← Previous", disabled=(idx == 0), width="stretch", type="secondary", key="quiz_prev"):
            quiz_state["index"] = idx - 1
            st.rerun()
    with nav2:
        if st.button("Next →", disabled=(idx == total - 1), width="stretch", type="secondary", key="quiz_next"):
            quiz_state["index"] = idx + 1
            st.rerun()
    with nav3:
        if st.button("Submit Quiz", width="stretch", key="quiz_submit"):
            result = score_quiz(QUIZ_QUESTIONS, answers)
            quiz_state["latest_result"] = result
            quiz_state["submitted"] = True
            workspace["quiz_attempts"].append(
                {
                    "score_percent": result["score_percent"],
                    "correct": result["correct"],
                    "incorrect": result["incorrect"],
                    "unanswered": result["unanswered"],
                    "total_questions": result["total_questions"],
                    "performance_message": result["performance_message"],
                }
            )
            st.rerun()

    st.caption(
        "Tip: You can move back and forth across all questions before submitting. "
        "Your latest score will also appear in your Personal Dashboard if you are signed in."
    )


# ---------------------------------------------------------------------------
# M. About Us
# ---------------------------------------------------------------------------
def page_about() -> None:
    render_page_header(
        "About the Project",
        "About CyberSafe",
        "Mission, educational objectives, and technology transparency behind this digital safety portal.",
    )
    c1, c2 = st.columns(2, gap="large")
    with c1:
        st.markdown(
            f"""
            <div class="cs-card">
                <h4 style="margin-top: 0;">What is CyberSafe?</h4>
                <p style="line-height: 1.65;">{safe_escape(ABOUT_CONTENT['intro'])}</p>
                <h4>Our Purpose</h4>
                <p style="line-height: 1.65;">{safe_escape(ABOUT_CONTENT['purpose'])}</p>
                <h4>Why Awareness Matters</h4>
                <p style="line-height: 1.65; margin-bottom: 0;">{safe_escape(ABOUT_CONTENT['why_it_matters'])}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        obj_html = "".join(f"<li>{safe_escape(o)}</li>" for o in ABOUT_CONTENT["objectives"])
        st.markdown(
            f"""
            <div class="cs-card">
                <h4 style="margin-top: 0;">Educational Objectives</h4>
                <ul style="line-height: 1.7; padding-left: 18px;">{obj_html}</ul>
                <h4>Technology &amp; Scope</h4>
                <p style="font-size: 0.92rem; line-height: 1.6; margin-bottom: 0;">
                    {safe_escape(ABOUT_CONTENT['scope_notice'])}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ---------------------------------------------------------------------------
# N. Contact & Feedback
# ---------------------------------------------------------------------------
def page_feedback() -> None:
    render_page_header(
        "Share Your Thoughts",
        "Contact & Feedback",
        "Suggest improvements, report unclear educational explanations, or share what topic you would like to learn next.",
    )
    st.info(
        "Transparency Disclosure: Feedback submitted on this page is validated and acknowledged only temporarily "
        "during your current session. It is NOT permanently saved to a database and is NOT sent to any external organization or authority."
    )

    with st.form("feedback_form", clear_on_submit=True):
        name = st.text_input("Your Name", placeholder="Enter your name")
        email = st.text_input("Your Email", placeholder="you@example.com")
        message = st.text_area(
            "Feedback Message",
            placeholder="Share your comments or suggestions (at least 10 characters)...",
            height=140,
        )
        submitted = st.form_submit_button("Submit Feedback", width="stretch")

        if submitted:
            err = validate_feedback_input(name, email, message)
            if err:
                st.error(err)
            else:
                st.session_state["feedback_submissions_count"] = (
                    st.session_state.get("feedback_submissions_count", 0) + 1
                )
                st.success(
                    f"Thank you, {name.strip()}! Your feedback was received temporarily in this session "
                    "and has not been saved permanently or transmitted externally."
                )

    count = st.session_state.get("feedback_submissions_count", 0)
    if count > 0:
        st.caption(f"Temporary feedback acknowledgments this session: {count}")


# ---------------------------------------------------------------------------
# Router & Footer
# ---------------------------------------------------------------------------
def main() -> None:
    inject_custom_css()
    active_page = render_sidebar()

    routes = {
        "Home": page_home,
        "Personal Dashboard": page_dashboard,
        "Cyber Threats": page_cyber_threats,
        "Cyber Safety Tips": page_safety_tips,
        "Scam Awareness": page_scam_awareness,
        "Learning Zone": page_learning_zone,
        "Phishing Awareness Lab": page_phishing_lab,
        "Password Strength Checker": page_password_checker,
        "Cybersecurity Quiz": page_quiz,
        "About Us": page_about,
        "Contact & Feedback": page_feedback,
        "Login": page_login,
        "Register": page_register,
    }
    routes.get(active_page, page_home)()

    st.markdown(
        """
        <div class="cs-footer">
            CyberSafe — Educational Cybersecurity Awareness Portal · Built with Python, Streamlit, JSON &amp; bcrypt
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
