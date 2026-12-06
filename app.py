
import streamlit as st
from main import run_pipeline
from core.rag_engine import ask_question

# Page configuration
st.set_page_config(
    page_title="AI Video Assistant",
    page_icon="🎬",
    layout="wide"
)

# Session state
if "result" not in st.session_state:
    st.session_state.result = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Sidebar
with st.sidebar:
    st.title("🎬 AI Video Assistant")
    st.caption("Video Intelligence Platform")

    st.divider()

    language = st.selectbox(
        "Transcription Language",
        ["english", "hinglish"]
    )

    if st.button("Clear Session"):
        st.session_state.result = None
        st.session_state.chat_history = []
        st.rerun()

    st.divider()
    st.caption("Powered by Whisper, Ollama & LangChain")


# Main heading
st.title("AI Video Assistant")
st.write(
    "Convert YouTube videos into summaries, insights and interactive conversations."
)

st.divider()

# Video input
st.subheader("Analyze Your Video")

source = st.text_input(
    "YouTube URL or local file path",
    placeholder="Paste your video URL here..."
)

if st.button("🚀 Analyze Video", type="primary"):

    if not source.strip():
        st.warning("Please enter a video URL or file path.")

    else:
        try:
            with st.spinner("Processing your video... Please wait."):

                result = run_pipeline(source.strip(), language)

            st.session_state.result = result
            st.session_state.chat_history = []

            st.success("Video analyzed successfully!")
            st.rerun()

        except Exception:
            import traceback
            st.error("Video processing failed.")
            st.code(traceback.format_exc())


# Results
if st.session_state.result:

    result = st.session_state.result

    st.divider()

    st.header(f"📌 {result['title']}")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Transcript Words",
        f"{len(result['transcript'].split()):,}"
    )

    col2.metric(
        "Action Items",
        len(result["action_items"].splitlines())
    )

    col3.metric(
        "Open Questions",
        len(result["open_questions"].splitlines())
    )

    st.divider()

    # Result tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📝 Summary",
        "✅ Action Items",
        "🔑 Decisions",
        "❓ Questions",
        "📄 Transcript"
    ])

    with tab1:
        st.subheader("Video Summary")
        st.write(result["summary"])

        st.download_button(
            "Download Summary",
            result["summary"],
            file_name="summary.txt"
        )

    with tab2:
        st.subheader("Action Items")
        st.write(result["action_items"])

        st.download_button(
            "Download Action Items",
            result["action_items"],
            file_name="action_items.txt"
        )

    with tab3:
        st.subheader("Key Decisions")
        st.write(result["key_decisions"])

    with tab4:
        st.subheader("Open Questions")
        st.write(result["open_questions"])

    with tab5:
        st.subheader("Full Transcript")

        st.text_area(
            "Transcript",
            result["transcript"],
            height=400
        )

        st.download_button(
            "Download Transcript",
            result["transcript"],
            file_name="transcript.txt"
        )

    # AI Chat
    st.divider()

    st.header("💬 Chat With Your Video")
    st.write("Ask questions about the analyzed video.")

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask a question about your video...")

    if prompt:

        st.session_state.chat_history.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):
                try:
                    answer = ask_question(
                        result["rag_chain"],
                        prompt
                    )

                    st.write(answer)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Chat error: {e}")

        st.rerun()

else:
    st.info("Enter a video URL above to get started.")
