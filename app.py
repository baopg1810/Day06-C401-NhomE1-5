import os
import json
import uuid
import time
import traceback
from datetime import datetime
import streamlit as st
from dotenv import load_dotenv
from main import analyze_symptoms

# ──────────────────────────────────────────────────
# ENV & PAGE CONFIG
# ──────────────────────────────────────────────────
load_dotenv()

st.set_page_config(
    page_title="MedGuide AI — Gợi ý Chuyên khoa",
    page_icon="👩‍⚕️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────
# LOG DIRECTORY SETUP
# ──────────────────────────────────────────────────
LOG_DIR = os.path.join(os.path.dirname(__file__), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

try:
    # ──────────────────────────────────────────────────
    # DATABASE LOAD
    # ──────────────────────────────────────────────────
    DB_PATH = os.path.join(os.path.dirname(__file__), "chatbot_database.json")
    try:
        with open(DB_PATH, "r", encoding="utf-8") as f:
            db_data = json.load(f)
    except Exception as e:
        raise RuntimeError(f"Không thể tải hoặc phân tích tệp cơ sở dữ liệu y tế '{os.path.basename(DB_PATH)}'. Chi tiết lỗi: {e}")

    def _save_conversation_log():
        """Persist the current conversation (messages list) to a JSON file."""
        try:
            if "session_id" not in st.session_state or not st.session_state.messages:
                return
            log_path = os.path.join(LOG_DIR, f"{st.session_state.session_id}.json")
            payload = {
                "session_id": st.session_state.session_id,
                "created_at": st.session_state.session_created,
                "updated_at": datetime.now().isoformat(),
                "model": st.session_state.get("model_option", ""),
                "messages": st.session_state.messages,
            }
            with open(log_path, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    # ──────────────────────────────────────────────────
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

    /* ─── Reset & Base ─── */
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    .block-container { padding-top: 3.5rem; max-width: 100%; }

    /* Theme-adaptive App and Layout colors */
    .stApp {
        background-color: var(--background-color) !important;
        color: var(--text-color) !important;
    }

    /* Style main buttons (e.g. Booking buttons) to be teal */
    .stButton > button {
        background-color: #5ba29c !important;
        color: white !important;
        border: none !important;
        border-radius: 20px !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        font-size: 0.92rem !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 2px 6px rgba(91,162,156,0.12) !important;
    }
    .stButton > button:hover {
        background-color: #4ba098 !important;
        color: white !important;
        box-shadow: 0 4px 12px rgba(91,162,156,0.25) !important;
    }

    /* Style Streamlit Chat Input container to match theme */
    div[data-testid="stChatInput"] {
        background-color: var(--secondary-background-color) !important;
        border: 1px solid rgba(128, 128, 128, 0.2) !important;
        border-radius: 24px !important;
        padding: 2px 8px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }
    div[data-testid="stChatInput"]:focus-within {
        border-color: #5ba29c !important;
        box-shadow: 0 0 0 1px #5ba29c !important;
    }
    div[data-testid="stChatInput"] textarea {
        background-color: transparent !important;
        color: var(--text-color) !important;
        outline: none !important;
        box-shadow: none !important;
    }
    /* Specifically disable focus border/shadow on inner elements to override default theme colors */
    div[data-testid="stChatInput"] textarea:focus,
    div[data-testid="stChatInput"] div {
        border-color: transparent !important;
        box-shadow: none !important;
        outline: none !important;
    }

    /* ─── Sidebar Overrides (Theme Adaptive) ─── */
    section[data-testid="stSidebar"] {
        background-color: var(--secondary-background-color) !important;
        border-right: 1px solid rgba(128, 128, 128, 0.15) !important;
    }
    section[data-testid="stSidebar"] .stMarkdown h1,
    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3,
    section[data-testid="stSidebar"] .stMarkdown h4 { color: var(--text-color) !important; }
    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] .stMarkdown li,
    section[data-testid="stSidebar"] label { color: var(--text-color) !important; opacity: 0.85; }

    /* Custom Sidebar Buttons Style */
    section[data-testid="stSidebar"] .stButton > button {
        background-color: var(--background-color) !important;
        color: var(--text-color) !important;
        border: 1px solid rgba(128, 128, 128, 0.25) !important;
        border-radius: 10px !important;
        transition: all 0.2s ease !important;
        box-shadow: none !important;
    }
    section[data-testid="stSidebar"] .stButton > button:hover {
        background-color: var(--secondary-background-color) !important;
        border-color: #5ba29c !important;
        color: #5ba29c !important;
    }

    /* ─── New Chat Button next to input ─── */
    .st-key-btn_new_chat button {
        border-radius: 50% !important;
        width: 44px !important;
        height: 44px !important;
        min-width: 44px !important;
        max-width: 44px !important;
        padding: 0 !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        font-size: 1.15rem !important;
        background-color: var(--secondary-background-color) !important;
        color: var(--text-color) !important;
        border: 1px solid rgba(128, 128, 128, 0.2) !important;
        box-shadow: none !important;
        transition: all 0.2s ease !important;
    }
    .st-key-btn_new_chat button:hover {
        background-color: rgba(128, 128, 128, 0.15) !important;
        color: #5ba29c !important;
        border-color: #5ba29c !important;
    }

    /* ─── Typing Bouncing Animation ─── */
    .typing-indicator {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        margin-left: 8px;
        vertical-align: middle;
    }
    .typing-indicator span {
        width: 7px;
        height: 7px;
        background-color: #5ba29c;
        border-radius: 50%;
        display: inline-block;
        animation: typing-bounce 1.4s infinite ease-in-out both;
    }
    .typing-indicator span:nth-child(1) { animation-delay: -0.32s; }
    .typing-indicator span:nth-child(2) { animation-delay: -0.16s; }
    @keyframes typing-bounce {
        0%, 80%, 100% { transform: scale(0.3); opacity: 0.4; }
        40% { transform: scale(1.0); opacity: 1; }
    }

    /* ─── Custom Chat Bubbles ─── */
    .user-msg-container {
        display: flex;
        flex-direction: column;
        align-items: flex-end;
        margin-bottom: 18px;
        width: 100%;
    }
    .user-msg-bubble {
        background-color: #5ba29c;
        color: white !important;
        padding: 12px 18px;
        border-radius: 18px 18px 4px 18px;
        max-width: 80%;
        font-size: 0.95rem;
        line-height: 1.5;
        box-shadow: 0 2px 6px rgba(0,0,0,0.05);
        font-family: 'Inter', sans-serif;
    }

    .ai-msg-container {
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        margin-bottom: 18px;
        width: 100%;
    }
    .ai-msg-bubble {
        background-color: var(--secondary-background-color);
        color: var(--text-color);
        border: 1px solid rgba(128, 128, 128, 0.15);
        padding: 14px 18px;
        border-radius: 18px 18px 18px 4px;
        max-width: 80%;
        font-size: 0.95rem;
        line-height: 1.55;
        box-shadow: 0 2px 6px rgba(0,0,0,0.02);
        font-family: 'Inter', sans-serif;
    }

    .out-of-scope-bubble {
        background-color: var(--secondary-background-color);
        color: var(--text-color);
        opacity: 0.85;
        border: 1px solid rgba(128, 128, 128, 0.15);
        padding: 14px 18px;
        border-radius: 18px 18px 18px 4px;
        max-width: 80%;
        font-size: 0.95rem;
        line-height: 1.55;
        font-family: 'Inter', sans-serif;
    }

    .red-flag-bubble {
        background-color: #fef2f2;
        color: #991b1b !important;
        border: 1px solid #fca5a5;
        padding: 14px 18px;
        border-radius: 18px 18px 18px 4px;
        max-width: 80%;
        font-size: 0.95rem;
        line-height: 1.55;
        font-family: 'Inter', sans-serif;
    }

    .error-bubble {
        background-color: #fef2f2;
        color: #991b1b !important;
        border: 1px solid #fca5a5;
        padding: 14px 18px;
        border-radius: 18px 18px 18px 4px;
        max-width: 80%;
        font-size: 0.9rem;
        line-height: 1.5;
        font-family: 'Inter', sans-serif;
    }

    .disclaimer {
        font-size: 0.8rem;
        color: var(--text-color);
        opacity: 0.6;
        text-align: center;
        margin-top: 40px;
        padding: 15px;
        border-top: 1px solid rgba(128, 128, 128, 0.15);
        font-family: 'Inter', sans-serif;
    }

    .typing-bubble {
        background-color: var(--secondary-background-color);
        color: var(--text-color);
        border: 1px solid rgba(128, 128, 128, 0.15);
        padding: 12px 18px;
        border-radius: 18px 18px 18px 4px;
        max-width: 80%;
        font-size: 0.95rem;
        box-shadow: 0 2px 6px rgba(0,0,0,0.02);
        font-family: 'Inter', sans-serif;
        display: inline-flex;
        align-items: center;
        gap: 4px;
    }

    @media (prefers-color-scheme: dark) {
        .red-flag-bubble {
            background-color: #2d1616;
            color: #fca5a5 !important;
            border-color: #7f1d1d;
        }
        .error-bubble {
            background-color: #2d1616;
            color: #fca5a5 !important;
            border-color: #7f1d1d;
        }
    }
    </style>
    """, unsafe_allow_html=True)

    # ──────────────────────────────────────────────────
    # SESSION STATE INIT
    # ──────────────────────────────────────────────────
    if "session_id" not in st.session_state:
        st.session_state.session_id = datetime.now().strftime("%Y%m%d_%H%M%S") + "_" + uuid.uuid4().hex[:6]
        st.session_state.session_created = datetime.now().isoformat()
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "history" not in st.session_state:
        st.session_state.history = []
    if "api_error" not in st.session_state:
        st.session_state.api_error = None

    # ──────────────────────────────────────────────────
    # SIDEBAR
    # ──────────────────────────────────────────────────
    MODEL_NAME = "gemini-3.1-flash-lite"
    model_option = MODEL_NAME

    with st.sidebar:
        st.markdown("## 👩‍⚕️ MedGuide AI")
        st.caption("Symptom-to-Specialty Assistant")

        st.markdown("---")
        st.markdown("#### 🧪 Kịch bản Test nhanh")

        preset_map = {}
        if db_data and "demo_test_cases" in db_data:
            for case in db_data["demo_test_cases"]:
                path_name = case.get("path", "")
                emoji = "⚪"
                if "Happy" in path_name:
                    emoji = "🟢"
                elif "Low-Confidence" in path_name or "Low" in path_name:
                    emoji = "🟡"
                elif "Red-Flag" in path_name or "Failure" in path_name:
                    emoji = "🔴"
                elif "Correction" in path_name:
                    emoji = "🔵"
                
                if "user_inputs" in case:
                    for idx, inp in enumerate(case["user_inputs"], 1):
                        preset_map[f"{emoji} {path_name} — Bước {idx}"] = inp
                else:
                    preset_map[f"{emoji} {path_name}"] = case.get("user_input", "")
        else:
            preset_map = {
                "🟢 Happy — Rõ ràng": "Đau họng, ho khản tiếng, sốt nhẹ 38 độ được 2 ngày nay.",
                "🟡 Low-conf — Mơ hồ": "Em thấy mệt mỏi và đau ê ẩm người, không rõ đau ở đâu.",
                "🔴 Red Flag — Cấp cứu": "Đau thắt ngực trái dữ dội, vã mồ hôi hột và khó thở lan ra vai trái.",
                "🔵 Correction — Bước 1": "Đau bụng",
                "🔵 Correction — Bước 2": "Đau bụng dữ dội vùng thượng vị ngay sau khi ăn, kèm buồn nôn, ợ chua.",
            }
        preset_map["⚫ Out of Scope"] = "Làm thế nào để viết code Python sắp xếp bằng QuickSort?"
        for label, text in preset_map.items():
            if st.button(label, use_container_width=True, key=f"preset_{label}"):
                st.session_state._pending_preset = text

        st.markdown("---")
        if st.button("🗑️ Xóa cuộc trò chuyện", use_container_width=True):
            _save_conversation_log()
            st.session_state.messages = []
            st.session_state.history = []
            st.session_state.api_error = None
            st.session_state.session_id = datetime.now().strftime("%Y%m%d_%H%M%S") + "_" + uuid.uuid4().hex[:6]
            st.session_state.session_created = datetime.now().isoformat()
            st.rerun()

    # ──────────────────────────────────────────────────
    # HERO BANNER
    # ──────────────────────────────────────────────────
    st.markdown("""
    <div style="background-color: #5ba29c; padding: 16px 20px; border-radius: 12px; display: flex; align-items: center; color: white; margin-bottom: 24px; box-shadow: 0 4px 12px rgba(91,162,156,0.15);">
        <div style="background-color: white; border-radius: 50%; width: 42px; height: 42px; display: flex; align-items: center; justify-content: center; margin-right: 15px; font-size: 22px; box-shadow: 0 2px 6px rgba(0,0,0,0.1);">👩‍⚕️</div>
        <div>
            <div style="font-size: 1.15rem; font-weight: 700; letter-spacing: 0.3px; font-family: 'Inter', sans-serif;">Trợ lý ảo MedGuide</div>
            <div style="font-size: 0.78rem; opacity: 0.9; font-weight: 400; margin-top: 2px; font-family: 'Inter', sans-serif;">Symptom-to-Specialty Assistant</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ──────────────────────────────────────────────────
    # RENDER CHAT HISTORY
    # ──────────────────────────────────────────────────

    def _render_user_msg(text):
        st.markdown(f"""
        <div class="user-msg-container">
            <span style="color: #8fa0a8; font-size: 0.78rem; font-weight: 500; margin-bottom: 4px; margin-right: 6px; font-family: 'Inter', sans-serif;">User</span>
            <div class="user-msg-bubble">
                {text}
            </div>
        </div>
        """, unsafe_allow_html=True)

    def _render_ai_msg(data, is_new=False):
        """Render a structured AI response inside a custom chat bubble (with optional streaming)."""
        st.markdown("""
        <div style="display: flex; align-items: center; margin-bottom: 4px; width: 100%; margin-top: 10px;">
            <div style="background-color: #5ba29c; border-radius: 50%; width: 22px; height: 22px; display: flex; align-items: center; justify-content: center; font-size: 11px; color: white; margin-right: 6px; font-weight: bold; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">👩‍⚕️</div>
            <span style="color: #4ba098; font-size: 0.78rem; font-weight: 700; font-family: 'Inter', sans-serif;">Trợ lý ảo MedGuide</span>
        </div>
        """, unsafe_allow_html=True)

        bubble_class = "ai-msg-bubble"
        content_html = ""

        if data.get("is_out_of_scope"):
            refusal = data.get("refusal_message", "Yêu cầu nằm ngoài phạm vi tư vấn y tế.")
            bubble_class = "out-of-scope-bubble"
            content_html = f"🚫 <b>Ngoài phạm vi hỗ trợ</b><br><br>{refusal}"

        elif data.get("is_red_flag"):
            warning = data.get("red_flag_warning", "Triệu chứng nguy hiểm!")
            bubble_class = "red-flag-bubble"
            content_html = (
                f"🚨 <b>CẢNH BÁO KHẨN CẤP</b><br><br>{warning}<br><br>"
                "➡️ Gọi ngay <b>Cấp cứu 115</b> hoặc đến cơ sở y tế gần nhất.<br><br>"
                "⛔ KHÔNG sử dụng đặt lịch thường quy cho các triệu chứng này."
            )

        else:
            confidence = data.get("confidence", "low")
            specs = data.get("suggested_specialties", [])
            questions = data.get("clarifying_questions", [])
            advice = data.get("general_advice", "")

            paragraphs = []
            if confidence in ["high", "medium"]:
                if specs:
                    paragraphs.append("<b>📋 Chuyên khoa gợi ý:</b>")
                    for s in specs:
                        name = s.get("name", "—")
                        cert = s.get("certainty", 50)
                        reason = s.get("reason", "")
                        paragraphs.append(f"🏥 <b>{name}</b> ({cert}% phù hợp)<br><i>Lý do:</i> {reason}")
                else:
                    paragraphs.append("AI chưa xác định được chuyên khoa phù hợp. Vui lòng cung cấp thêm thông tin triệu chứng.")
                
                if confidence == "medium" and questions:
                    q_list = "<br>".join([f"<b>{i}.</b> {q}" for i, q in enumerate(questions, 1)])
                    paragraphs.append(f"❓ <b>Để gợi ý chính xác hơn, vui lòng trả lời thêm:</b><br>{q_list}")
            else:
                paragraphs.append("ℹ️ Vui lòng cung cấp thêm thông tin triệu chứng hoặc trả lời câu hỏi làm rõ dưới đây để AI phân tích chuyên khoa phù hợp.")
                if questions:
                    q_list = "<br>".join([f"<b>{i}.</b> {q}" for i, q in enumerate(questions, 1)])
                    paragraphs.append(f"<b>Để gợi ý chính xác hơn, vui lòng trả lời thêm:</b><br>{q_list}")

            if advice:
                paragraphs.append(f"💡 <b>Lời khuyên:</b> {advice}")

            content_html = "<br><br>".join(paragraphs)

        bubble_placeholder = st.empty()
        
        if is_new:
            current_html = ""
            i = 0
            n = len(content_html)
            while i < n:
                char = content_html[i]
                if char == "<":
                    tag = ""
                    while i < n and content_html[i] != ">":
                        tag += content_html[i]
                        i += 1
                    if i < n:
                        tag += ">"
                        i += 1
                    current_html += tag
                else:
                    current_html += char
                    i += 1
                    bubble_html = f"""
                    <div class="ai-msg-container">
                        <div class="{bubble_class}">
                            {current_html}
                        </div>
                    </div>
                    """
                    bubble_placeholder.markdown(bubble_html, unsafe_allow_html=True)
                    time.sleep(0.003)

        bubble_html = f"""
        <div class="ai-msg-container">
            <div class="{bubble_class}">
                {content_html}
            </div>
        </div>
        """
        bubble_placeholder.markdown(bubble_html, unsafe_allow_html=True)

        if data.get("is_red_flag"):
            st.button(
                "☎️ Gọi Cấp Cứu 115",
                type="primary",
                use_container_width=True,
                key=f"emergency_{uuid.uuid4().hex[:6]}",
            )
        elif not data.get("is_out_of_scope") and data.get("confidence") in ["high", "medium"]:
            specs = data.get("suggested_specialties", [])
            for s in specs:
                name = s.get("name", "—")
                st.button(
                    f"📅 Đặt lịch khám — {name}",
                    key=f"book_{name}_{uuid.uuid4().hex[:4]}",
                    use_container_width=True,
                )

    def _render_error(err_msg):
        err_lower = err_msg.lower()
        is_network_err = any(kw in err_lower for kw in [
            "connection", "socket", "dns", "retry", "pool", "offline", 
            "unreachable", "timeout", "http", "host", "503", "504", "network"
        ])
        
        if is_network_err:
            title = "⚠️ Mất Kết Nối Internet"
            desc = "Không thể kết nối đến máy chủ Google Gemini. Vui lòng kiểm tra lại kết nối mạng của bạn."
        else:
            title = "⚠️ Lỗi Hệ Thống"
            desc = "Đã xảy ra sự cố không mong muốn khi phân tích triệu chứng."

        st.markdown(f"""
        <div style="display: flex; align-items: center; margin-bottom: 4px; width: 100%; margin-top: 10px;">
            <span style="color: #ef4444; font-size: 0.78rem; font-weight: 600; margin-left: 6px;">{title}</span>
        </div>
        <div class="ai-msg-container">
            <div class="error-bubble">
                <b>{desc}</b><br><br>
                <i>Chi tiết kỹ thuật:</i><br>
                <code>{err_msg}</code><br><br>
                <b>Cách khắc phục gợi ý:</b><br>
                • Kiểm tra kết nối Wi-Fi hoặc mạng dây của bạn<br>
                • Xác nhận xem API Key trong file <code>.env</code> có hoạt động không
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Thử lại kết nối", key=f"retry_api_{uuid.uuid4().hex[:6]}", use_container_width=True):
            # Pop the error message
            if st.session_state.messages and st.session_state.messages[-1]["role"] == "error":
                st.session_state.messages.pop()
            # Pop and retrieve the last user message
            last_user_msg = None
            if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
                last_user_msg = st.session_state.messages.pop().get("content")
            
            if last_user_msg:
                st.session_state._pending_preset = last_user_msg
            st.rerun()



    # Replay history
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            _render_user_msg(msg["content"])
        elif msg["role"] == "assistant":
            _render_ai_msg(msg["data"])
        elif msg["role"] == "error":
            _render_error(msg["content"])

    # ──────────────────────────────────────────────────
    # CHAT INPUT
    # ──────────────────────────────────────────────────
    api_key_loaded = bool(os.getenv("GEMINI_API_KEY"))

    if not api_key_loaded:
        st.warning("⚠️ **Thiếu API Key** — Tạo file `.env` chứa `GEMINI_API_KEY=...` để kích hoạt.")

    preset_value = st.session_state.pop("_pending_preset", None)

    with st.bottom:
        col1, col2 = st.columns([0.93, 0.07], vertical_alignment="center")
        with col1:
            user_input = st.chat_input(
                placeholder="Mô tả triệu chứng của bạn… (VD: đau đầu, chóng mặt, buồn nôn từ sáng nay)",
                disabled=not api_key_loaded,
            )
        with col2:
            if st.button("➕", use_container_width=True, help="Tạo cuộc trò chuyện mới", key="btn_new_chat"):
                _save_conversation_log()
                st.session_state.messages = []
                st.session_state.history = []
                st.session_state.api_error = None
                st.session_state.session_id = datetime.now().strftime("%Y%m%d_%H%M%S") + "_" + uuid.uuid4().hex[:6]
                st.session_state.session_created = datetime.now().isoformat()
                st.rerun()

    if preset_value and api_key_loaded:
        user_input = preset_value

    if user_input and api_key_loaded:
        st.session_state.messages.append({
            "role": "user",
            "content": user_input,
            "timestamp": datetime.now().isoformat(),
        })
        _render_user_msg(user_input)

        typing_placeholder = st.empty()
        with typing_placeholder.container():
            st.markdown("""
            <div style="display: flex; align-items: center; margin-bottom: 4px; width: 100%; margin-top: 10px;">
                <div style="background-color: #5ba29c; border-radius: 50%; width: 22px; height: 22px; display: flex; align-items: center; justify-content: center; font-size: 11px; color: white; margin-right: 6px; font-weight: bold; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">👩‍⚕️</div>
                <span style="color: #4ba098; font-size: 0.78rem; font-weight: 700; font-family: 'Inter', sans-serif;">Trợ lý ảo MedGuide</span>
            </div>
            <div class="ai-msg-container">
                <div class="typing-bubble">
                    <span>Đang phân tích triệu chứng</span>
                    <div class="typing-indicator">
                        <span></span>
                        <span></span>
                        <span></span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        result = None
        try:
            result = analyze_symptoms(
                symptoms=user_input,
                model_name=model_option,
                history=st.session_state.history,
                db_data=db_data,
            )

            st.session_state.messages.append({
                "role": "assistant",
                "data": result,
                "timestamp": datetime.now().isoformat(),
            })
            st.session_state.history.append({
                "input": user_input,
                "suggested_specialties": result.get("suggested_specialties", []),
                "confidence": result.get("confidence", "low"),
                "is_red_flag": result.get("is_red_flag", False),
                "is_out_of_scope": result.get("is_out_of_scope", False),
            })
            st.session_state.api_error = None

        except Exception as e:
            err_str = str(e)
            st.session_state.messages.append({
                "role": "error",
                "content": err_str,
                "timestamp": datetime.now().isoformat(),
            })
            st.session_state.api_error = err_str

        _save_conversation_log()

        typing_placeholder.empty()
        if st.session_state.api_error is None:
            _render_ai_msg(result, is_new=True)
        else:
            _render_error(st.session_state.api_error)
            
        st.rerun()

    # ──────────────────────────────────────────────────
    # FOOTER DISCLAIMER
    # ──────────────────────────────────────────────────
    st.markdown("""
    <div class="disclaimer">
        ⚕️ MedGuide AI chỉ mang tính chất <b>định hướng</b> — không thay thế chẩn đoán y khoa chính thức.<br>
        Mọi quyết định y tế cần được xác nhận bởi bác sĩ chuyên khoa.
    </div>
    """, unsafe_allow_html=True)

except Exception as main_err:
    st.markdown("""
    <div style="background-color: #fef2f2; border: 1px solid #fca5a5; padding: 24px; border-radius: 12px; margin-top: 20px; font-family: 'Inter', sans-serif;">
        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 12px;">
            <span style="font-size: 28px;">🚨</span>
            <h3 style="color: #991b1b; margin: 0; font-weight: 700;">Hệ Thống Gặp Sự Cố Ngoài Ý Muốn!</h3>
        </div>
        <p style="color: #7f1d1d; font-size: 0.95rem; line-height: 1.5; margin-bottom: 16px;">
            Ứng dụng MedGuide AI đã gặp một lỗi hệ thống đột ngột. Hãy thử tải lại trang hoặc xóa cuộc trò chuyện để phục hồi hoạt động.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🔄 Tải lại trang (Rerun)", key="rerun_crash_btn"):
        st.rerun()
        
    with st.expander("🛠️ Chi tiết lỗi kỹ thuật (Dành cho nhà phát triển)", expanded=True):
        st.code(traceback.format_exc(), language="python")
