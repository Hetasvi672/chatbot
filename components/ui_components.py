"""
UI Components for AI Chatbot Application
Contains reusable UI components and layouts
"""

import streamlit as st
import time

def render_header():
    """Render the main header section"""
    st.markdown("""
    <div class="header-container fade-in-up">
        <h1 class="main-title">🤖 AI Assistant</h1>
        <p class="subtitle">Powered by Google Gemini • Upload PDFs or ask direct questions</p>
    </div>
    """, unsafe_allow_html=True)

def render_tab_description():
    """Render the tab description section"""
    st.markdown("""
    <div style="margin: 2rem 0;">
        <p style="text-align: center; color: rgba(255, 255, 255, 0.8); margin-bottom: 2rem; font-size: 1.1rem;">Choose how you want to interact with the AI assistant</p>
    </div>
    """, unsafe_allow_html=True)

def render_document_upload_section():
    """Render the document upload section header"""
    st.markdown("""
    <div style="margin-top: 2rem;">
        <h2 style="text-align: center; color: #ffffff; margin-bottom: 2rem; font-weight: 600; font-size: 1.8rem;">📄 Document Upload & Analysis</h2>
    </div>
    """, unsafe_allow_html=True)

def render_file_upload_card():
    """Render the file upload card"""
    st.markdown("""
    <div class="custom-card fade-in-up">
        <h3 style="color: #667eea; margin-bottom: 1rem; font-weight: 600;">📄 Document Upload</h3>
    </div>
    """, unsafe_allow_html=True)

def render_pdf_question_section():
    """Render the PDF question section"""
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.15) 0%, rgba(118, 75, 162, 0.15) 100%);
        padding: 2rem;
        border-radius: 15px;
        border: 1px solid rgba(102, 126, 234, 0.3);
        margin-top: 3rem;
    ">
        <h3 style="color: #ffffff; margin-bottom: 1rem; font-weight: 600; font-size: 1.4rem; text-align: center;">❓ Ask Questions About Your Documents</h3>
        <p style="color: rgba(255, 255, 255, 0.8); text-align: center; margin: 0;">Get specific answers from your uploaded PDFs</p>
    </div>
    """, unsafe_allow_html=True)

def render_general_question_section():
    """Render the general question section"""
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(76, 175, 80, 0.15) 0%, rgba(139, 195, 74, 0.15) 100%);
        padding: 2rem;
        border-radius: 15px;
        border: 1px solid rgba(76, 175, 80, 0.3);
        margin-top: 3rem;
    ">
        <h3 style="color: #ffffff; margin-bottom: 1rem; font-weight: 600; font-size: 1.4rem; text-align: center;">💬 Or Ask Any General Question</h3>
        <p style="color: rgba(255, 255, 255, 0.8); text-align: center; margin: 0;">Get answers to any question - no document required!</p>
    </div>
    """, unsafe_allow_html=True)

def render_input_container():
    """Render a styled input container"""
    st.markdown("""
    <div style="
        background: rgba(255, 255, 255, 0.05);
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin: 1rem 0;
    ">
    </div>
    """, unsafe_allow_html=True)

def render_general_chat_header():
    """Render the general chat tab header"""
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(156, 39, 176, 0.15) 0%, rgba(233, 30, 99, 0.15) 100%);
        padding: 2rem;
        border-radius: 15px;
        border: 1px solid rgba(156, 39, 176, 0.3);
        margin-bottom: 2rem;
        text-align: center;
    ">
        <h3 style="color: #ffffff; margin-bottom: 1rem; font-weight: 600; font-size: 1.5rem;">💬 General AI Assistant</h3>
        <p style="color: rgba(255, 255, 255, 0.8); margin: 0; font-size: 1.1rem;">Ask any question - no document upload required!</p>
    </div>
    """, unsafe_allow_html=True)

def render_chat_history_header(chat_type="general"):
    """Render chat history header"""
    title = "Recent General Conversations" if chat_type == "general" else "Recent Document Conversations"
    description = "Your last 5 general chat conversations" if chat_type == "general" else "Your last 5 document-related conversations"
    
    st.markdown(f"""
    <div style="
        background: rgba(255, 255, 255, 0.05);
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin: 2rem 0;
    ">
        <h4 style="color: #ffffff; margin-bottom: 1rem; font-weight: 600; text-align: center; font-size: 1.3rem;">💭 {title}</h4>
        <p style="color: rgba(255, 255, 255, 0.7); text-align: center; margin: 0;">{description}</p>
    </div>
    """, unsafe_allow_html=True)

def render_ask_anything_section():
    """Render the ask anything section"""
    st.markdown("""
    <div style="
        background: rgba(102, 126, 234, 0.1);
        padding: 2rem;
        margin: 2rem 0;
        border-radius: 15px;
        border: 1px solid rgba(102, 126, 234, 0.3);
        backdrop-filter: blur(10px);
    ">
        <h4 style="color: #ffffff; margin-bottom: 1rem; font-weight: 600; text-align: center; font-size: 1.3rem;">🤔 Ask Anything</h4>
        <p style="color: rgba(255, 255, 255, 0.8); text-align: center; margin-bottom: 1.5rem; font-size: 1rem;">Get instant answers to any question!</p>
    </div>
    """, unsafe_allow_html=True)

def render_chat_message(question, answer, question_type="general"):
    """Render a chat message with proper styling"""
    bg_color = "rgba(102, 126, 234, 0.3)" if question_type == "general" else "rgba(76, 175, 80, 0.3)"
    border_color = "#667eea" if question_type == "general" else "#4CAF50"
    
    st.markdown(f"""
    <div class="chat-message fade-in-up">
        <div class="chat-question" style="color: #ffffff !important; background: {bg_color} !important; padding: 1rem !important; border-radius: 10px !important; border-left: 4px solid {border_color} !important; font-weight: 600 !important; font-size: 1.1rem !important; margin-bottom: 0.8rem !important;">
            <strong style="color: #ffffff !important;">Q:</strong> <span style="color: #ffffff !important; font-weight: 600 !important;">{question}</span>
        </div>
        <div class="chat-answer">{answer}</div>
    </div>
    """, unsafe_allow_html=True)

def render_sources(source_files):
    """Render source files information"""
    if source_files:
        st.markdown("**📚 Sources:**")
        for source in source_files:
            st.markdown(f"""
            <div style="background: rgba(102, 126, 234, 0.1); padding: 0.5rem; margin: 0.3rem 0; border-radius: 8px; border-left: 3px solid #667eea;">
                📄 {source}
            </div>
            """, unsafe_allow_html=True)

def render_out_of_context_warning():
    """Render out of context warning"""
    st.markdown("""
    <div style="background: rgba(255, 152, 0, 0.1); border: 1px solid rgba(255, 152, 0, 0.3); border-radius: 12px; padding: 1rem; margin-top: 1rem;">
        <p style="color: #ff9800; margin: 0;">⚠️ This question appears to be outside the document context.</p>
    </div>
    """, unsafe_allow_html=True)

def render_footer():
    """Render the application footer"""
    st.markdown("""
    <div style="margin-top: 4rem; text-align: center; padding: 2rem; background: rgba(255, 255, 255, 0.05); border-radius: 16px; backdrop-filter: blur(10px);">
        <p style="color: #a0a0a0; margin: 0; font-size: 0.9rem;">
            🤖 Powered by <strong style="color: #667eea;">Google Gemini</strong> •
            Built with <strong style="color: #667eea;">Streamlit</strong> & <strong style="color: #667eea;">LangChain</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)

def show_success_and_rerun(message, delay=0.5):
    """Show success message and rerun the app"""
    st.success(message)
    time.sleep(delay)
    st.rerun()
