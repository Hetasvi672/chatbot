"""
PDF Processing utilities for AI Chatbot Application
Contains functions for processing PDF files and creating vector stores
"""

import os
import tempfile
import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

def process_pdfs(pdf_files):
    """
    Process multiple PDF files and create a combined vector store for document analysis.

    Args:
        pdf_files (list): List of uploaded PDF files.

    Returns:
        tuple: (vectorstore, chunks) or (None, None) if processing fails.
    """
    try:
        all_chunks = []
        
        for i, pdf_file in enumerate(pdf_files):
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
                tmp_file.write(pdf_file.getvalue())
                tmp_file_path = tmp_file.name
            
            # Load PDF content
            loader = PyPDFLoader(tmp_file_path)
            documents = loader.load()
            
            # Clean up temporary file
            os.unlink(tmp_file_path)
            
            # Split documents into manageable chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )
            chunks = text_splitter.split_documents(documents)
            
            # Add metadata to chunks
            for chunk in chunks:
                chunk.metadata['source'] = pdf_file.name
                chunk.metadata['file_index'] = i
            
            all_chunks.extend(chunks)
        
        if not all_chunks:
            st.error("No content extracted from PDFs")
            return None, None
        
        # Create embeddings and vector store
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        vectorstore = FAISS.from_documents(all_chunks, embeddings)
        
        return vectorstore, all_chunks
        
    except Exception as e:
        st.error(f"Error processing PDFs: {str(e)}")
        return None, None

def display_uploaded_files(uploaded_files):
    """
    Display uploaded files with modern styling.
    
    Args:
        uploaded_files (list): List of uploaded PDF files.
    """
    if uploaded_files:
        # Display uploaded files with modern styling
        st.markdown("""
        <div class="custom-card" style="margin-top: 1rem;">
            <h4 style="color: #667eea; margin-bottom: 1rem;">📁 Selected Files</h4>
        </div>
        """, unsafe_allow_html=True)

        for i, file in enumerate(uploaded_files):
            st.markdown(f"""
            <div style="background: rgba(255, 255, 255, 0.1); padding: 0.8rem; margin: 0.5rem 0; border-radius: 8px; border-left: 3px solid #667eea;">
                <strong style="color: #ffffff; font-size: 1rem;">{i+1}. {file.name}</strong>
                <span style="color: #b0b0b0; margin-left: 1rem; font-size: 0.9rem;">({file.size / 1024:.1f} KB)</span>
            </div>
            """, unsafe_allow_html=True)

def display_pdf_summary(summary):
    """
    Display PDF summary with modern styling.
    
    Args:
        summary (str): The generated summary text.
    """
    if summary:
        st.markdown("""
        <div class="custom-card fade-in-up" style="margin-top: 2rem;">
            <h3 style="color: #667eea; margin-bottom: 1rem; font-weight: 600;">📊 Document Summary</h3>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="chat-message summary-content">
            {summary}
        </div>
        """, unsafe_allow_html=True)
