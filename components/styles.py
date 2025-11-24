"""
CSS Styles for AI Chatbot Application
Contains all custom styling for the Streamlit interface
"""

import streamlit as st

def apply_custom_styles():
    """Apply custom CSS styles to the Streamlit app"""
    st.markdown("""
    <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

        /* Global Styles */
        .stApp {
            background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
            font-family: 'Inter', sans-serif;
        }

        /* Hide Streamlit branding */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}

        /* Main container */
        .main-container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 2rem;
        }

        /* Header styling */
        .header-container {
            text-align: center;
            margin-bottom: 3rem;
            padding: 2rem;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 20px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }

        .main-title {
            font-size: 3.5rem;
            font-weight: 700;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.5rem;
            text-shadow: 0 0 30px rgba(102, 126, 234, 0.3);
        }

        .subtitle {
            font-size: 1.2rem;
            color: #a0a0a0;
            font-weight: 400;
            margin-bottom: 0;
        }

        /* Card styling */
        .custom-card {
            background: rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 2rem;
            margin: 1rem 0;
            border: 1px solid rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            transition: all 0.3s ease;
        }

        .custom-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
            border-color: rgba(102, 126, 234, 0.3);
        }

        /* Enhanced Tab styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 15px;
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%);
            border-radius: 15px;
            padding: 1rem;
            margin-bottom: 2rem;
            border: 1px solid rgba(102, 126, 234, 0.2);
            backdrop-filter: blur(10px);
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
        }

        .stTabs [data-baseweb="tab"] {
            height: 70px;
            padding: 0 35px;
            background: rgba(255, 255, 255, 0.08);
            border-radius: 12px;
            color: rgba(255, 255, 255, 0.9);
            font-weight: 700;
            font-size: 2rem;
            border: 1px solid rgba(255, 255, 255, 0.15);
            transition: all 0.3s ease;
            min-width: 250px;
            display: flex;
            align-items: center;
            justify-content: center;
            letter-spacing: 0.5px;
        }

        .stTabs [data-baseweb="tab"]:hover {
            background: rgba(255, 255, 255, 0.15);
            border-color: rgba(102, 126, 234, 0.4);
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.2);
            color: #ffffff;
        }

        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
            color: white !important;
            font-weight: 600 !important;
            border: 1px solid #667eea !important;
            box-shadow: 0 6px 25px rgba(102, 126, 234, 0.4) !important;
            transform: translateY(-2px) !important;
        }

        /* Input styling for question fields */
        .stTextInput > div > div > input {
            background: #ffffff !important;
            border: 1px solid rgba(255, 255, 255, 0.2) !important;
            border-radius: 12px !important;
            color: #000000 !important;
            font-size: 16px !important;
            padding: 12px 16px !important;
            transition: all 0.3s ease !important;
        }

        .stTextInput > div > div > input:focus {
            border-color: #667eea !important;
            box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2) !important;
            background: #ffffff !important;
            color: #000000 !important;
        }

        /* Placeholder text styling */
        .stTextInput > div > div > input::placeholder {
            color: rgba(0, 0, 0, 0.6) !important;
            opacity: 1 !important;
        }

        /* Input label styling */
        .stTextInput > label {
            color: white !important;
            font-weight: 500 !important;
        }

        /* Text input container */
        .stTextInput > div {
            color: white !important;
        }

        /* Additional input field styling */
        input[type="text"] {
            color: white !important;
            background: rgba(255, 255, 255, 0.1) !important;
        }

        /* Button styling */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 12px 24px;
            font-weight: 600;
            font-size: 16px;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }

        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
        }
    </style>
    """, unsafe_allow_html=True)

def apply_file_uploader_styles():
    """Apply specific styles for file uploader components"""
    st.markdown("""
    <style>
        /* File uploader styling */
        .stFileUploader > div {
            background: rgba(255, 255, 255, 0.05);
            border: 2px dashed rgba(255, 255, 255, 0.2);
            border-radius: 16px;
            padding: 2rem;
            text-align: center;
            transition: all 0.3s ease;
            color: #ffffff !important;
        }

        .stFileUploader > div:hover {
            border-color: #667eea;
            background: rgba(102, 126, 234, 0.1);
        }

        /* File uploader text styling */
        .stFileUploader label {
            color: #ffffff !important;
            font-weight: 500 !important;
        }

        .stFileUploader div, .stFileUploader p, .stFileUploader span {
            color: #ffffff !important;
        }

        /* File uploader help text */
        .stFileUploader small {
            color: rgba(255, 255, 255, 0.7) !important;
        }

        /* Drag and drop text */
        .stFileUploader [data-testid="stFileUploaderDropzone"] {
            color: #ffffff !important;
        }

        .stFileUploader [data-testid="stFileUploaderDropzone"] * {
            color: #ffffff !important;
        }

        /* Enhanced drag and drop zone styling */
        [data-testid="stFileUploaderDropzone"] {
            background: rgba(255, 255, 255, 0.05) !important;
            border: 2px dashed rgba(255, 255, 255, 0.3) !important;
            border-radius: 16px !important;
            color: #ffffff !important;
            padding: 2rem !important;
            text-align: center !important;
        }

        [data-testid="stFileUploaderDropzone"] * {
            color: #ffffff !important;
            font-weight: 500 !important;
        }

        [data-testid="stFileUploaderDropzone"] p {
            color: #ffffff !important;
            font-size: 1rem !important;
            margin: 0.5rem 0 !important;
        }

        [data-testid="stFileUploaderDropzone"] div {
            color: #ffffff !important;
        }

        [data-testid="stFileUploaderDropzone"]:hover {
            border-color: #667eea !important;
            background: rgba(102, 126, 234, 0.1) !important;
        }

        /* File uploader instructions text */
        .stFileUploader [data-testid="stFileUploaderDropzone"] [data-testid="stMarkdownContainer"] {
            color: #ffffff !important;
        }

        .stFileUploader [data-testid="stFileUploaderDropzone"] [data-testid="stMarkdownContainer"] * {
            color: #ffffff !important;
        }

        /* File uploader button - Browse files button styling */
        .stFileUploader button,
        [data-testid="stFileUploader"] button,
        .stFileUploader [role="button"],
        [data-testid="stFileUploader"] [role="button"],
        [data-testid="stFileUploaderDropzone"] button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 8px 16px !important;
            font-weight: 600 !important;
            font-size: 14px !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3) !important;
        }

        .stFileUploader button:hover,
        [data-testid="stFileUploader"] button:hover,
        .stFileUploader [role="button"]:hover,
        [data-testid="stFileUploader"] [role="button"]:hover {
            transform: translateY(-1px) !important;
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4) !important;
            color: #ffffff !important;
        }
    </style>
    """, unsafe_allow_html=True)

def apply_drag_drop_text_fix():
    """Apply specific fix for drag and drop text visibility"""
    st.markdown("""
    <style>
        /* Force drag and drop text visibility */
        .stFileUploader [data-testid="stFileUploaderDropzone"],
        [data-testid="stFileUploaderDropzone"],
        .stFileUploader [data-testid="stFileUploaderDropzone"] *,
        [data-testid="stFileUploaderDropzone"] *,
        .stFileUploader [data-testid="stFileUploaderDropzone"] p,
        [data-testid="stFileUploaderDropzone"] p,
        .stFileUploader [data-testid="stFileUploaderDropzone"] div,
        [data-testid="stFileUploaderDropzone"] div,
        .stFileUploader [data-testid="stFileUploaderDropzone"] span,
        [data-testid="stFileUploaderDropzone"] span {
            color: #ffffff !important;
            font-weight: 500 !important;
            font-size: 1rem !important;
        }

        /* Drag and drop instruction text */
        .stFileUploader [data-testid="stFileUploaderDropzone"] [data-testid="stMarkdownContainer"],
        [data-testid="stFileUploaderDropzone"] [data-testid="stMarkdownContainer"] {
            color: #ffffff !important;
        }

        .stFileUploader [data-testid="stFileUploaderDropzone"] [data-testid="stMarkdownContainer"] *,
        [data-testid="stFileUploaderDropzone"] [data-testid="stMarkdownContainer"] * {
            color: #ffffff !important;
            font-weight: 500 !important;
        }

        /* Specific text elements in dropzone */
        .stFileUploader [data-testid="stFileUploaderDropzone"] .uploadedFileName,
        [data-testid="stFileUploaderDropzone"] .uploadedFileName,
        .stFileUploader [data-testid="stFileUploaderDropzone"] .uploadInstructions,
        [data-testid="stFileUploaderDropzone"] .uploadInstructions {
            color: #ffffff !important;
            font-weight: 500 !important;
        }
    </style>
    """, unsafe_allow_html=True)

def apply_chat_styles():
    """Apply styles for chat messages and conversations"""
    st.markdown("""
    <style>
        /* Chat message styling */
        .chat-message {
            background: rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 1.5rem;
            margin: 1rem 0;
            border-left: 4px solid #667eea;
            backdrop-filter: blur(10px);
        }

        .chat-question {
            color: #ffffff !important;
            font-weight: 600 !important;
            margin-bottom: 0.8rem !important;
            font-size: 1.1rem !important;
            background: rgba(102, 126, 234, 0.3) !important;
            padding: 1rem !important;
            border-radius: 10px !important;
            border-left: 4px solid #667eea !important;
            text-shadow: 0 1px 2px rgba(0,0,0,0.5) !important;
            display: block !important;
        }

        .chat-answer {
            color: #ffffff !important;
            line-height: 1.7 !important;
            font-size: 1rem !important;
            font-weight: 400 !important;
            margin-top: 0.8rem !important;
            padding: 1rem !important;
            background: rgba(255, 255, 255, 0.05) !important;
            border-radius: 10px !important;
            border-left: 4px solid #4CAF50 !important;
        }

        /* Summary content styling */
        .summary-content {
            color: #ffffff;
            line-height: 1.6;
        }

        .summary-content h2, .summary-content h3, .summary-content h4 {
            color: #667eea;
            margin-top: 1.5rem;
            margin-bottom: 0.8rem;
        }

        .summary-content strong {
            color: #e0e0e0;
            font-weight: 600;
        }
    </style>
    """, unsafe_allow_html=True)

def apply_comprehensive_text_styles():
    """Apply comprehensive text visibility styles"""
    st.markdown("""
    <style>
        /* Comprehensive text visibility fixes */
        .stApp, .stApp * {
            color: inherit !important;
        }

        /* Force visibility for all possible text containers */
        div[data-testid="stMarkdownContainer"] p,
        div[data-testid="stMarkdownContainer"] div,
        div[data-testid="stMarkdownContainer"] span,
        div[data-testid="stText"] p,
        div[data-testid="stText"] div,
        div[data-testid="stText"] span {
            color: #ffffff !important;
            font-weight: 500 !important;
        }

        /* Universal text visibility - catch all approach */
        .stApp label,
        .stApp small,
        .stApp .help,
        .stApp [class*="help"],
        .stApp [data-testid] label,
        .stApp [data-testid] small,
        .stApp [data-testid] p,
        .stApp [data-testid] div,
        .stApp [data-testid] span {
            color: #ffffff !important;
        }

        /* Spinner styling */
        .stSpinner > div > div {
            color: #ffffff !important;
            font-weight: 500 !important;
            font-size: 1rem !important;
        }

        [data-testid="stSpinner"] * {
            color: #ffffff !important;
        }

        /* Custom animations */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .fade-in-up {
            animation: fadeInUp 0.6s ease-out;
        }

        /* Scrollbar styling */
        ::-webkit-scrollbar {
            width: 8px;
        }

        ::-webkit-scrollbar-track {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 4px;
        }

        ::-webkit-scrollbar-thumb {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 4px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
        }
    </style>
    """, unsafe_allow_html=True)
