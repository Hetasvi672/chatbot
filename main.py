"""
Main Application File for AI Chatbot
Refactored version with modular components
"""

import streamlit as st
import time
from dotenv import load_dotenv

# Import custom components
from components.styles import (
    apply_custom_styles,
    apply_file_uploader_styles,
    apply_chat_styles,
    apply_comprehensive_text_styles,
    apply_drag_drop_text_fix
)
from components.llm_utils import get_llm, answer_question, answer_direct_question, generate_summary
from components.pdf_processor import process_pdfs, display_uploaded_files, display_pdf_summary
from components.ui_components import (
    render_header, render_tab_description, render_document_upload_section,
    render_file_upload_card, render_pdf_question_section, render_general_question_section,
    render_input_container, render_general_chat_header, render_chat_history_header,
    render_ask_anything_section, render_chat_message, render_sources,
    render_out_of_context_warning, render_footer, show_success_and_rerun
)

# Load environment variables
load_dotenv()

# Configure Streamlit page settings
st.set_page_config(
    page_title="AI Assistant - Powered by Gemini",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Apply all custom styles
apply_custom_styles()
apply_file_uploader_styles()
apply_chat_styles()
apply_comprehensive_text_styles()

# Initialize session state variables
if 'pdf_processed' not in st.session_state:
    st.session_state.pdf_processed = False
if 'vectorstore' not in st.session_state:
    st.session_state.vectorstore = None
if 'pdf_summary' not in st.session_state:
    st.session_state.pdf_summary = ""
if 'document_chat_history' not in st.session_state:
    st.session_state.document_chat_history = []
if 'document_direct_chat_history' not in st.session_state:
    st.session_state.document_direct_chat_history = []
if 'general_chat_history' not in st.session_state:
    st.session_state.general_chat_history = []

def handle_pdf_processing(uploaded_files):
    """Handle PDF processing workflow"""
    with st.spinner("🔄 Processing your documents..."):
        # Get LLM instance
        llm = get_llm()
        if llm is None:
            return

        # Process PDFs
        vectorstore, chunks = process_pdfs(uploaded_files)

        if vectorstore and chunks:
            st.session_state.vectorstore = vectorstore
            st.session_state.pdf_processed = True

            # Generate summary
            with st.spinner("✨ Generating intelligent summary..."):
                summary = generate_summary(chunks, llm)
                st.session_state.pdf_summary = summary

            show_success_and_rerun("🎉 Documents processed successfully!")

def handle_pdf_question(pdf_question):
    """Handle PDF-related questions"""
    with st.spinner("🧠 Analyzing your documents..."):
        llm = get_llm()
        if llm:
            answer, source_files = answer_question(
                pdf_question,
                st.session_state.vectorstore,
                llm
            )

            render_chat_message(pdf_question, answer, "document")
            render_sources(source_files)

            if "out of context" in answer.lower() or "cannot be answered" in answer.lower():
                render_out_of_context_warning()

def handle_direct_question(question, tab_type="general"):
    """Handle direct questions"""
    with st.spinner("🤖 AI is thinking..."):
        llm = get_llm()
        if llm:
            answer = answer_direct_question(question, llm)
            render_chat_message(question, answer, tab_type)

            # Add to appropriate chat history
            if tab_type == "general":
                st.session_state.general_chat_history.append((question, answer))
                if len(st.session_state.general_chat_history) > 10:
                    st.session_state.general_chat_history = st.session_state.general_chat_history[-10:]
            else:
                st.session_state.document_direct_chat_history.append((question, answer))

def render_document_tab():
    """Render the Document Q&A tab"""
    render_document_upload_section()

    # Create columns for better layout
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        render_file_upload_card()

        # Apply specific drag and drop text fix
        apply_drag_drop_text_fix()

        uploaded_files = st.file_uploader(
            "Choose PDF files to analyze",
            type=['pdf'],
            accept_multiple_files=True,
            help="Upload one or multiple PDF files to analyze together",
            label_visibility="collapsed"
        )

        display_uploaded_files(uploaded_files)

        # Process button
        if st.button("🚀 Process Documents", type="primary", use_container_width=True):
            if uploaded_files:
                handle_pdf_processing(uploaded_files)
            else:
                st.warning("⚠️ Please upload PDF files first!")

    # Display summary if available
    display_pdf_summary(st.session_state.pdf_summary)

    # PDF Question Section - only show if documents are processed
    if st.session_state.pdf_processed:
        render_pdf_question_section()

        with st.container():
            render_input_container()
            pdf_question = st.text_input(
                "Ask a question about your documents:",
                placeholder="What are the main topics discussed? Summarize the key findings...",
                key="pdf_question",
                label_visibility="collapsed"
            )

        st.markdown("<div style='margin: 1rem 0;'></div>", unsafe_allow_html=True)
        if st.button("🔍 Analyze Documents", type="primary", use_container_width=True, key="pdf_answer_btn"):
            if not pdf_question:
                st.warning("⚠️ Please enter a question first!")
            else:
                handle_pdf_question(pdf_question)

    # General question section in document tab
    render_general_question_section()

    with st.container():
        render_input_container()
        direct_question_tab1 = st.text_input(
            "Ask any general question:",
            placeholder="What is artificial intelligence? How does machine learning work?...",
            key="direct_question_tab1",
            label_visibility="collapsed"
        )

    st.markdown("<div style='margin: 1rem 0;'></div>", unsafe_allow_html=True)
    if st.button("🚀 Get AI Response", type="primary", use_container_width=True, key="direct_answer_btn_tab1"):
        if not direct_question_tab1:
            st.warning("⚠️ Please enter a question first!")
        else:
            handle_direct_question(direct_question_tab1, "document")

    # Clear document chat history button
    if st.session_state.document_chat_history or st.session_state.document_direct_chat_history:
        st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
        if st.button("🗑️ Clear Document Chat History", type="secondary", use_container_width=True, key="clear_doc_history"):
            # Clear document chat histories
            st.session_state.document_chat_history = []
            st.session_state.document_direct_chat_history = []

            # Clear document tab input fields
            if 'pdf_question' in st.session_state:
                del st.session_state['pdf_question']
            if 'direct_question_tab1' in st.session_state:
                del st.session_state['direct_question_tab1']

            show_success_and_rerun("✨ Document chat history cleared!")

def render_general_chat_tab():
    """Render the General Chat tab"""
    render_general_chat_header()

    if st.session_state.general_chat_history:
        render_chat_history_header("general")

        for i, (q, a) in enumerate(reversed(st.session_state.general_chat_history[-5:])):
            with st.expander(f"💬 {q[:60]}..." if len(q) > 60 else f"💬 {q}", expanded=False):
                render_chat_message(q, a, "general")

    # Enhanced input section
    render_ask_anything_section()

    with st.container():
        render_input_container()
        direct_question = st.text_input(
            "Ask any question:",
            placeholder="What is artificial intelligence? How does machine learning work?...",
            key="direct_question",
            label_visibility="collapsed"
        )

    # Always show the button
    if st.button("🚀 Get AI Response", type="primary", use_container_width=True, key="direct_answer_btn"):
        if not direct_question:
            st.warning("⚠️ Please enter a question first!")
        else:
            handle_direct_question(direct_question, "general")

    if st.session_state.general_chat_history:
        st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
        if st.button("🗑️ Clear General Chat History", type="secondary", use_container_width=True):
            # Clear general chat history only
            st.session_state.general_chat_history = []

            # Clear input fields
            if 'direct_question' in st.session_state:
                del st.session_state['direct_question']

            show_success_and_rerun("✨ General chat history cleared!")

def main():
    """Main application function"""
    # Header section
    render_header()
    render_tab_description()

    # Create tabs
    tab1, tab2 = st.tabs(["📄  Document Q&A", "💬  General Chat"])

    with tab1:
        render_document_tab()

    with tab2:
        render_general_chat_tab()

    # Footer
    render_footer()

if __name__ == "__main__":
    main()
