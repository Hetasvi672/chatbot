"""
LLM Utilities for AI Chatbot Application
Contains functions for interacting with Google Gemini LLM
"""

import os
import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

def get_llm():
    """
    Retrieve the Google Gemini LLM instance using the API key from environment variables.

    Returns:
        ChatGoogleGenerativeAI: Initialized LLM instance or None if API key is missing.
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        st.error("Please set GOOGLE_API_KEY in your .env file")
        return None
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key
    )

def answer_question(question, vectorstore, llm):
    """
    Answer questions based on the content of processed PDFs using vector search.

    Args:
        question (str): User's question.
        vectorstore (FAISS): Vector store containing PDF content.
        llm (ChatGoogleGenerativeAI): Initialized language model.

    Returns:
        tuple: (answer_text, source_files) or error message.
    """
    try:
        # Search for relevant documents
        docs = vectorstore.similarity_search(question, k=5)

        if not docs:
            return "I couldn't find relevant information in the PDFs to answer this question.", []

        # Create context from relevant documents
        context = "\n".join([doc.page_content for doc in docs])

        # Get source files for relevant documents
        source_files = list(set([doc.metadata.get('source', 'Unknown') for doc in docs]))

        # Define QA prompt
        qa_prompt = PromptTemplate(
            input_variables=["context", "question"],
            template="""Based on the following context from multiple PDF documents, please answer the question.
            If the question cannot be answered from the provided context, respond with "This question is out of the PDF context."

            Context: {context}

            Question: {question}

            Answer:"""
        )

        # Process QA chain
        qa_chain = qa_prompt | llm
        answer = qa_chain.invoke({"context": context, "question": question})

        answer_text = answer.content if hasattr(answer, 'content') else str(answer)
        return answer_text, source_files

    except Exception as e:
        st.error(f"Error answering question: {str(e)}")
        return "Error processing your question.", []

def answer_direct_question(question, llm):
    """
    Answer direct questions without relying on PDF context.

    Args:
        question (str): User's question.
        llm (ChatGoogleGenerativeAI): Initialized language model.

    Returns:
        str: Answer to the question or error message.
    """
    try:
        # Define direct QA prompt
        direct_qa_prompt = PromptTemplate(
            input_variables=["question"],
            template="""You are a helpful AI assistant. Please answer the following question to the best of your knowledge.
            Be informative, accurate, and concise in your response.

            Question: {question}

            Answer:"""
        )

        # Process direct QA chain
        direct_qa_chain = direct_qa_prompt | llm
        answer = direct_qa_chain.invoke({"question": question})

        answer_text = answer.content if hasattr(answer, 'content') else str(answer)
        return answer_text

    except Exception as e:
        st.error(f"Error answering direct question: {str(e)}")
        return "Error processing your question."

def generate_summary(chunks, llm):
    """
    Generate a concise summary of the content from all processed PDF chunks.

    Args:
        chunks (list): List of document chunks.
        llm (ChatGoogleGenerativeAI): Initialized language model.

    Returns:
        str: Formatted summary of the documents.
    """
    try:
        # Group chunks by source file
        files_content = {}
        for chunk in chunks:
            source = chunk.metadata.get('source', 'Unknown')
            if source not in files_content:
                files_content[source] = []
            files_content[source].append(chunk.page_content)
        
        # Create brief summaries for each file
        summaries = []
        for filename, content_list in files_content.items():
            file_text = "\n".join(content_list)
            if len(file_text) > 3000:
                file_text = file_text[:3000]
            
            file_summary_prompt = PromptTemplate(
                input_variables=["filename", "text"],
                template="""Provide a very brief summary (2-3 sentences) of the main content from {filename}.
                
                Content: {text}
                
                Brief Summary:"""
            )
            
            file_summary_chain = file_summary_prompt | llm
            file_summary = file_summary_chain.invoke({"filename": filename, "text": file_text})
            summaries.append(f"**{filename}**: {file_summary.content if hasattr(file_summary, 'content') else str(file_summary)}")
        
        # Generate overall summary
        overall_prompt = PromptTemplate(
            input_variables=["summaries"],
            template="""Based on these document summaries, provide a very brief overview (3-4 sentences) highlighting the main themes.
            
            Document Summaries:
            {summaries}
            
            Brief Overview:"""
        )
        
        overall_chain = overall_prompt | llm
        overall_summary = overall_chain.invoke({"summaries": "\n\n".join(summaries)})
        
        final_summary = "## Document Summaries\n\n" + "\n\n".join(summaries)
        final_summary += "\n\n## Key Themes\n\n" + (overall_summary.content if hasattr(overall_summary, 'content') else str(overall_summary))
        
        return final_summary
        
    except Exception as e:
        st.error(f"Error generating summary: {str(e)}")
        return "Error generating summary."
