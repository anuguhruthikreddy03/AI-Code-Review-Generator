import json
import streamlit as st
from streamlit_ace import st_ace

from dotenv import load_dotenv

from parser import CodeReview
from prompt import prompt
from model import llm

from langchain_core.output_parsers import PydanticOutputParser

from langfuse_config import langfuse_client, langfuse_handler

load_dotenv()

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="AI Code Review Generator",
    page_icon="💻",
    layout="wide"
)

# Custom CSS for rich aesthetics and dark/light responsive layout
st.markdown("""
<style>
    /* Premium aesthetics CSS */
    .metric-card {
        background: rgba(128, 128, 128, 0.05);
        border: 1px solid rgba(128, 128, 128, 0.15);
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
        transition: transform 0.2s, box-shadow 0.2s;
        margin-bottom: 20px;
    }
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.1);
        border-color: rgba(128, 128, 128, 0.25);
    }
    .metric-value {
        font-size: 26px;
        font-weight: 700;
        margin-top: 5px;
    }
    
    /* Responsive text colors for Code Quality levels */
    .quality-Excellent { color: #00E676; }
    .quality-Good { color: #29B6F6; }
    .quality-Fair { color: #FFA726; }
    .quality-Poor { color: #EF5350; }
    
    /* Responsive text colors for Effort levels */
    .effort-Low { color: #00E676; }
    .effort-Medium { color: #FFA726; }
    .effort-High { color: #EF5350; }

    /* Issue card layouts */
    .issue-card {
        border-radius: 8px;
        padding: 15px;
        margin-bottom: 12px;
        border-left: 6px solid;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.02);
    }
    
    .issue-Critical {
        background-color: rgba(239, 83, 80, 0.08);
        border-left-color: #EF5350;
        border: 1px solid rgba(239, 83, 80, 0.15);
        border-left-width: 6px;
    }
    .issue-Warning {
        background-color: rgba(255, 167, 38, 0.08);
        border-left-color: #FFA726;
        border: 1px solid rgba(255, 167, 38, 0.15);
        border-left-width: 6px;
    }
    .issue-Info {
        background-color: rgba(41, 182, 246, 0.08);
        border-left-color: #29B6F6;
        border: 1px solid rgba(41, 182, 246, 0.15);
        border-left-width: 6px;
    }
    
    .issue-header {
        font-weight: 600;
        font-size: 15px;
        margin-bottom: 5px;
        display: flex;
        justify-content: space-between;
    }
    .issue-desc {
        font-size: 14px;
        opacity: 0.9;
        line-height: 1.5;
    }
</style>
""", unsafe_allow_html=True)

st.title("💻 AI Code Review Generator")
st.markdown("Advanced Code Review Analysis with LangChain, Gemini API, and Langfuse Observability.")

# -------------------------
# STATE MANAGEMENT
# -------------------------
if "result_dict" not in st.session_state:
    st.session_state.result_dict = None
if "current_trace_id" not in st.session_state:
    st.session_state.current_trace_id = None
if "feedback_submitted" not in st.session_state:
    st.session_state.feedback_submitted = False
if "last_language" not in st.session_state:
    st.session_state.last_language = "python"
if "last_code" not in st.session_state:
    st.session_state.last_code = ""

# -------------------------
# CONFIGURATION SIDEBAR
# -------------------------
with st.sidebar:
    st.header("Settings")
    language = st.selectbox(
        "Programming Language",
        ["python", "java", "javascript", "c", "cpp", "html", "css"]
    )
    theme = st.radio("Editor Theme", ["dark", "light"])
    
    st.divider()
    if langfuse_client:
        st.success("🟢 Langfuse Connected")
    else:
        st.warning("🟡 Langfuse Disabled (No credentials)")

# -------------------------
# CODE EDITOR
# -------------------------
code_input = st_ace(
    placeholder="Paste your code snippet here to review...",
    language=language,
    theme="monokai" if theme == "dark" else "github",
    height=300
)

# -------------------------
# OUTPUT PARSER
# -------------------------
parser = PydanticOutputParser(pydantic_object=CodeReview)

# -------------------------
# REVIEW ACTION
# -------------------------
if st.button("Review Code", type="primary"):
    if not code_input.strip():
        st.warning("Please enter code snippet to continue.")
    else:
        with st.spinner("Analyzing code quality and performance..."):
            try:
                # 1. Handle Langfuse tracing
                trace_id = None
                callbacks = []
                if langfuse_client:
                    try:
                        trace = langfuse_client.trace(
                            name="code-review-run",
                            metadata={
                                "language": language,
                                "application": "code-review-generator"
                            }
                        )
                        trace_id = trace.id
                        callbacks = [trace.get_langchain_handler()]
                    except Exception as trace_err:
                        print(f"Error starting Langfuse trace: {trace_err}")
                elif langfuse_handler:
                    callbacks = [langfuse_handler]

                # 2. Format Chat Messages using ChatPromptTemplate
                formatted_messages = prompt.format_messages(
                    code=code_input,
                    language=language,
                    format_instructions=parser.get_format_instructions()
                )

                # 3. Call LLM
                response = llm.invoke(
                    formatted_messages,
                    config={
                        "callbacks": callbacks,
                        "metadata": {
                            "application": "code-review-generator",
                            "language": language
                        }
                    }
                )

                # 4. Clean and parse output content
                content = response.content.strip()
                if content.startswith("```json"):
                    content = content[7:]
                if content.startswith("```"):
                    content = content[3:]
                if content.endswith("```"):
                    content = content[:-3]
                content = content.strip()

                result = parser.parse(content)
                result_dict = result.model_dump()

                # 5. Save results to Session State
                st.session_state.result_dict = result_dict
                st.session_state.current_trace_id = trace_id
                st.session_state.feedback_submitted = False
                st.session_state.last_language = language
                st.session_state.last_code = code_input

            except Exception as e:
                st.error(f"Error during code review: {str(e)}")
                st.stop()

# -------------------------
# DISPLAY RESULTS
# -------------------------
if st.session_state.result_dict is not None:
    res = st.session_state.result_dict
    
    st.divider()
    st.success("Review Completed Successfully!")

    # Quality Level, Issues, and Suggestions Count Columns
    q_level = res.get("code_quality_level", "Unknown")
    issues = res.get("identified_issues", [])
    suggestions = res.get("improvement_suggestions", [])
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 13px; opacity: 0.7; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px;">Overall Code Quality</div>
            <div class="metric-value quality-{q_level}">{q_level}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 13px; opacity: 0.7; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px;">Identified Issues</div>
            <div class="metric-value" style="color: #EF5350;">{len(issues)}</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 13px; opacity: 0.7; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px;">Refactoring Suggestions</div>
            <div class="metric-value" style="color: #29B6F6;">{len(suggestions)}</div>
        </div>
        """, unsafe_allow_html=True)

    # Summary
    st.subheader("📝 Review Summary")
    st.info(res.get("review_summary", "No summary provided."))

    # Issues Categorization (Categorizing the list of strings by scanning for keywords)
    st.subheader("🔍 Identified Issues")
    if not issues:
        st.success("No issues identified in your code!")
    else:
        critical_issues = []
        warning_issues = []
        info_issues = []

        for issue in issues:
            issue_lower = issue.lower()
            if any(k in issue_lower for k in ["syntax", "error", "critical", "bug", "crash", "invalid", "fail", "missing"]):
                critical_issues.append(issue)
            elif any(k in issue_lower for k in ["warning", "unused", "deprecated", "redundant", "smell"]):
                warning_issues.append(issue)
            else:
                info_issues.append(issue)

        if critical_issues:
            with st.expander(f"🔴 Critical Issues ({len(critical_issues)})", expanded=True):
                for issue in critical_issues:
                    st.markdown(f"""
                    <div class="issue-card issue-Critical">
                        <div class="issue-header">
                            <span>Critical Issue / Error</span>
                            <span style="color: #EF5350; font-weight: 700;">CRITICAL</span>
                        </div>
                        <div class="issue-desc">{issue}</div>
                    </div>
                    """, unsafe_allow_html=True)

        if warning_issues:
            with st.expander(f"🟠 Warnings ({len(warning_issues)})", expanded=True):
                for issue in warning_issues:
                    st.markdown(f"""
                    <div class="issue-card issue-Warning">
                        <div class="issue-header">
                            <span>Warning / Code Smell</span>
                            <span style="color: #FFA726; font-weight: 700;">WARNING</span>
                        </div>
                        <div class="issue-desc">{issue}</div>
                    </div>
                    """, unsafe_allow_html=True)

        if info_issues:
            with st.expander(f"🔵 Info / Style ({len(info_issues)})", expanded=False):
                for issue in info_issues:
                    st.markdown(f"""
                    <div class="issue-card issue-Info">
                        <div class="issue-header">
                            <span>Information / Best Practice</span>
                            <span style="color: #29B6F6; font-weight: 700;">INFO</span>
                        </div>
                        <div class="issue-desc">{issue}</div>
                    </div>
                    """, unsafe_allow_html=True)

    # Actionable suggestions
    st.subheader("💡 Improvement & Refactoring Suggestions")
    if not suggestions:
        st.write("No refactoring suggestions recommended.")
    else:
        for idx, sug in enumerate(suggestions):
            st.markdown(f"""
            <div style="background: rgba(41, 182, 246, 0.04); border: 1px solid rgba(41, 182, 246, 0.15); border-left: 5px solid #29B6F6; border-radius: 8px; padding: 15px; margin-bottom: 12px;">
                <strong style="color: #29B6F6; font-size: 14px;">💡 Suggestion #{idx + 1}</strong>
                <div style="margin-top: 5px; font-size: 14px; line-height: 1.5;">{sug}</div>
            </div>
            """, unsafe_allow_html=True)

    # Raw JSON & download
    with st.expander("📄 Developer Options: Raw JSON Report"):
        json_output = json.dumps(res, indent=4)
        st.code(json_output, language="json")
        st.download_button(
            label="Download JSON Report",
            data=json_output,
            file_name="review_report.json",
            mime="application/json"
        )

    # -------------------------
    # HUMAN EVALUATION FORM
    # -------------------------
    st.divider()
    st.subheader("⭐ Human Evaluation")
    if st.session_state.current_trace_id:
        st.caption(f"Langfuse Trace ID: `{st.session_state.current_trace_id}`")
    
    if st.session_state.feedback_submitted:
        st.success("Thank you! Your feedback has been captured and sent to Langfuse.")
    else:
        with st.form("evaluation_form"):
            rating = st.slider("Rate the usefulness of this review (1 = useless, 5 = extremely helpful)", 1, 5, 3)
            feedback = st.text_area("Write any additional feedback here...")
            submit_btn = st.form_submit_button("Submit Review Feedback")
            
            if submit_btn:
                if langfuse_client and st.session_state.current_trace_id:
                    try:
                        langfuse_client.score(
                            trace_id=st.session_state.current_trace_id,
                            name="user-evaluation",
                            value=rating,
                            comment=feedback
                        )
                        langfuse_client.flush()
                        st.session_state.feedback_submitted = True
                        st.rerun()
                    except Exception as score_err:
                        st.error(f"Failed to log feedback to Langfuse: {score_err}")
                else:
                    st.success("Feedback submitted!")
                    st.session_state.feedback_submitted = True
                    st.rerun()