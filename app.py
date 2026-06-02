import json
import time
import os
from datetime import datetime

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


# =============================
# CONFIG
# =============================

N8N_WEBHOOK_URL = os.environ.get("N8N_WEBHOOK_URL")

st.set_page_config(
    page_title="Personal AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =============================
# SESSION STATE
# =============================

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I’m ready to help with Gmail, Calendar, Tasks, Notes, Expenses, Docs, and Web Search.",
            "duration": None,
        }
    ]

if "queued_prompt" not in st.session_state:
    st.session_state.queued_prompt = None


# =============================
# CSS
# =============================

st.markdown(
    """
<style>
[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(circle at top left, rgba(59, 130, 246, 0.12), transparent 28%),
        radial-gradient(circle at top right, rgba(20, 184, 166, 0.10), transparent 30%),
        linear-gradient(135deg, #0b1120 0%, #0f172a 55%, #111827 100%);
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    max-width: 1240px;
}

#MainMenu, footer {
    visibility: hidden;
}

[data-testid="stSidebar"] {
    background: rgba(2, 6, 23, 0.92);
    border-right: 1px solid rgba(148, 163, 184, 0.14);
}

[data-testid="stSidebar"] * {
    color: #e5e7eb;
}

h1, h2, h3 {
    color: #f8fafc;
    letter-spacing: -0.04em;
}

p, div, span {
    color: #e5e7eb;
}

.hero {
    padding: 28px 30px;
    border-radius: 24px;
    border: 1px solid rgba(148, 163, 184, 0.15);
    background: linear-gradient(135deg, rgba(15, 23, 42, 0.94), rgba(30, 41, 59, 0.55));
    box-shadow: 0 24px 70px rgba(0, 0, 0, 0.28);
    animation: fadeIn 0.45s ease-out;
}

.hero-label {
    color: #67e8f9;
    font-size: 0.76rem;
    font-weight: 750;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.hero-title {
    color: #f8fafc;
    font-size: 2.35rem;
    font-weight: 850;
    line-height: 1.05;
    margin-bottom: 10px;
}

.hero-subtitle {
    color: #94a3b8;
    max-width: 780px;
    line-height: 1.7;
    font-size: 0.98rem;
}

.chip-row {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 18px;
}

.chip {
    padding: 7px 11px;
    border-radius: 999px;
    border: 1px solid rgba(148, 163, 184, 0.16);
    background: rgba(15, 23, 42, 0.70);
    color: #cbd5e1;
    font-size: 0.78rem;
    font-weight: 650;
}

.panel {
    padding: 18px;
    border-radius: 20px;
    border: 1px solid rgba(148, 163, 184, 0.14);
    background: rgba(15, 23, 42, 0.62);
    box-shadow: 0 18px 45px rgba(0, 0, 0, 0.18);
}

.panel-title {
    color: #f8fafc;
    font-weight: 800;
    margin-bottom: 6px;
}

.panel-text {
    color: #94a3b8;
    font-size: 0.88rem;
    line-height: 1.6;
}

[data-testid="stChatMessage"] {
    border-radius: 18px;
    padding: 14px 16px;
    margin-bottom: 12px;
    border: 1px solid rgba(148, 163, 184, 0.12);
    background: rgba(2, 6, 23, 0.34);
    animation: messageIn 0.25s ease-out;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    color: #e5e7eb;
    line-height: 1.65;
}

[data-testid="stChatInput"] textarea {
    border-radius: 999px !important;
    background: rgba(15, 23, 42, 0.96) !important;
    color: #f8fafc !important;
    border: 1px solid rgba(148, 163, 184, 0.20) !important;
}

.stButton > button {
    width: 100%;
    border-radius: 14px;
    border: 1px solid rgba(148, 163, 184, 0.16);
    background: rgba(15, 23, 42, 0.76);
    color: #e5e7eb;
    font-weight: 650;
    padding: 0.62rem 0.75rem;
    transition: all 0.18s ease;
}

.stButton > button:hover {
    transform: translateY(-1px);
    border-color: rgba(45, 212, 191, 0.45);
    background: rgba(20, 184, 166, 0.12);
    color: #f8fafc;
}

.stTextInput input {
    border-radius: 14px !important;
    background: rgba(15, 23, 42, 0.88) !important;
    color: #f8fafc !important;
    border: 1px solid rgba(148, 163, 184, 0.18) !important;
}

.meta {
    color: #94a3b8;
    font-size: 0.78rem;
    margin-top: 8px;
}

.thinking-box {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    color: #a5f3fc;
    font-weight: 700;
}

.pulse-dot {
    width: 7px;
    height: 7px;
    background: #2dd4bf;
    border-radius: 50%;
    animation: pulse 1s infinite ease-in-out;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(8px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes messageIn {
    from {
        opacity: 0;
        transform: translateY(7px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes pulse {
    0%, 100% {
        opacity: 0.35;
        transform: scale(0.85);
    }
    50% {
        opacity: 1;
        transform: scale(1.1);
    }
}
</style>
""",
    unsafe_allow_html=True,
)


# =============================
# HELPERS
# =============================

def extract_reply(data):
    if isinstance(data, str):
        return data.strip()

    if isinstance(data, list):
        if not data:
            return "Workflow completed, but no response was returned."
        return extract_reply(data[0])

    if isinstance(data, dict):
        for key in ["output", "reply", "response", "message", "text", "answer", "content"]:
            value = data.get(key)

            if isinstance(value, str) and value.strip():
                return value.strip()

            if isinstance(value, (dict, list)):
                nested = extract_reply(value)
                if nested:
                    return nested

        return json.dumps(data, indent=2, ensure_ascii=False)

    return str(data)


def call_n8n(message):
    response = requests.post(
        N8N_WEBHOOK_URL,
        json={
            "message": message,
            "source": "streamlit",
            "timestamp": datetime.now().isoformat(),
        },
        timeout=180,
    )

    response.raise_for_status()

    raw = response.text.strip()

    if not raw:
        return (
            "The workflow ran, but n8n returned an empty response. "
            "Check your Respond to Webhook node and make sure it returns JSON."
        )

    try:
        return extract_reply(response.json())
    except ValueError:
        return raw


def render_message(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("duration") is not None:
            st.markdown(
                f"<div class='meta'>Completed in {message['duration']}s</div>",
                unsafe_allow_html=True,
            )


def stream_response(text, placeholder):
    """
    n8n sends a full response, not real streaming.
    This creates a clean typing reveal after the response is received.
    """
    if not text:
        placeholder.markdown("")
        return

    words = text.split(" ")
    displayed = ""

    for i, word in enumerate(words):
        displayed += word + " "

        # update every few words for smooth but not slow animation
        if i % 3 == 0 or i == len(words) - 1:
            placeholder.markdown(displayed + "▌")
            time.sleep(0.025)

    placeholder.markdown(text)


def queue_prompt(text):
    st.session_state.queued_prompt = text


# =============================
# SIDEBAR
# =============================

with st.sidebar:
    st.markdown("## Assistant")
    st.caption("n8n personal workflow interface")

    st.divider()

    st.markdown("### Quick Actions")

    quick_actions = {
        "Summarize latest emails": "Summarize my latest 3 emails.",
        "Today’s calendar": "What events do I have on my calendar today?",
        "Create meeting": "Create a meeting tomorrow at 10 AM called Test Meeting.",
        "Expense summary": "Check my expenses for this month and give me total and category-wise breakdown.",
        "Pending tasks": "Show my pending tasks.",
        "Create notes": "Create a Google Doc note with sample n8n project ideas.",
    }

    for label, text in quick_actions.items():
        if st.button(label):
            queue_prompt(text)
            st.rerun()

    st.divider()

    if st.button("Clear conversation"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Conversation cleared. What would you like to do next?",
                "duration": None,
            }
        ]
        st.rerun()

    st.divider()

    st.caption(f"Local time: {datetime.now().strftime('%d %b %Y · %I:%M %p')}")


# =============================
# HEADER
# =============================

st.markdown(
    """
<div class="hero">
    <div class="hero-label">Personal AI Workspace</div>
    <div class="hero-title">Your n8n Assistant</div>
    <div class="hero-subtitle">
        A clean control panel for your automations — email, calendar, tasks,
        documents, expenses, notes, and web search in one focused workspace.
    </div>
    <div class="chip-row">
        <span class="chip">Gmail</span>
        <span class="chip">Calendar</span>
        <span class="chip">Tasks</span>
        <span class="chip">Google Docs</span>
        <span class="chip">Google Sheets</span>
        <span class="chip">Web Search</span>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

st.write("")


# =============================
# LAYOUT
# =============================

left, right = st.columns([0.72, 0.28], gap="large")

with right:
    st.markdown(
        """
<div class="panel">
    <div class="panel-title">Connected Tools</div>
    <div class="panel-text">
        Gmail, Calendar, Docs, Sheets, Tasks, Calculator, and Search are routed through your n8n workflow.
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.write("")

    st.markdown(
        """
<div class="panel">
    <div class="panel-title">Best Requests</div>
    <div class="panel-text">
        Try: “Summarize my unread emails”, “Create a meeting tomorrow”, or “Show this month’s expenses”.
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.write("")

    st.markdown(
        """
<div class="panel">
    <div class="panel-title">Status</div>
    <div class="panel-text">
        Production webhook connected. Keep your n8n workflow active for live requests.
    </div>
</div>
""",
        unsafe_allow_html=True,
    )


with left:
    for message in st.session_state.messages:
        render_message(message)

    user_input = st.chat_input("Ask me anything...")

    prompt = st.session_state.queued_prompt or user_input

    if prompt:
        st.session_state.queued_prompt = None

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt,
                "duration": None,
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            thinking = st.empty()
            thinking.markdown(
                """
<div class="thinking-box">
    <span class="pulse-dot"></span>
    Working through your n8n workflow...
</div>
""",
                unsafe_allow_html=True,
            )

            start_time = time.time()

            try:
                reply = call_n8n(prompt)
                duration = round(time.time() - start_time, 1)

                thinking.empty()

                response_placeholder = st.empty()
                stream_response(reply, response_placeholder)

                st.markdown(
                    f"<div class='meta'>Completed in {duration}s</div>",
                    unsafe_allow_html=True,
                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": reply,
                        "duration": duration,
                    }
                )

            except requests.exceptions.Timeout:
                thinking.empty()

                error_msg = (
                    "The request timed out. Your n8n workflow may still be running. "
                    "Try again or reduce the number of tools being used."
                )

                st.error(error_msg)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_msg,
                        "duration": None,
                    }
                )

            except requests.exceptions.ConnectionError:
                thinking.empty()

                error_msg = "Could not connect to n8n. Make sure n8n is running and the webhook URL is correct."

                st.error(error_msg)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_msg,
                        "duration": None,
                    }
                )

            except Exception as e:
                thinking.empty()

                error_msg = f"Request failed: {e}"

                st.error(error_msg)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_msg,
                        "duration": None,
                    }
                )

        st.rerun()