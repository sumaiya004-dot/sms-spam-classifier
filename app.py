import streamlit as st
import pickle
import string
from nltk.corpus import stopwords
import nltk
from nltk.stem.porter import PorterStemmer

# Configurstreamlit run app.pye the page first (must be the first Streamlit command)
st.set_page_config(page_title="Spam Detector", page_icon="🛡️", layout="centered")

# Custom CSS for premium design
st.markdown("""
<style>
    /* Gradient Background for the whole app */
    .stApp {
        background: linear-gradient(135deg, #1e1e2f, #252542);
        color: #ffffff;
        font-family: 'Inter', sans-serif;
    }
    
    /* Header Styling */
    h1 {
        color: #00e5ff !important;
        text-align: center;
        font-weight: 800;
        letter-spacing: 1px;
        text-shadow: 0px 4px 15px rgba(0, 229, 255, 0.4);
        margin-bottom: 0rem;
    }
    
    .subtitle {
        text-align: center;
        color: #a0a0b8;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }

    /* Text Area Styling */
    .stTextArea textarea {
        background-color: rgba(255, 255, 255, 0.05) !important;
        color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        padding: 15px !important;
        font-size: 1rem !important;
        box-shadow: inset 0 2px 4px rgba(0,0,0,0.2) !important;
    }
    
    .stTextArea textarea:focus {
        border-color: #00e5ff !important;
        box-shadow: 0 0 10px rgba(0, 229, 255, 0.3) !important;
    }

    /* Button Styling */
    .stButton>button {
        width: 200px !important;
        margin: 0 auto;
        border-radius: 12px;
        background: linear-gradient(90deg, #00c6ff, #0072ff);
        color: white !important;
        font-weight: bold;
        font-size: 1.1rem;
        padding: 0.6rem 0;
        border: none;
        box-shadow: 0 4px 15px rgba(0, 114, 255, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(0, 114, 255, 0.6);
        color: white !important;
    }

    /* Result Boxes */
    .result-spam {
        padding: 20px;
        background: rgba(255, 75, 75, 0.1);
        border: 1px solid rgba(255, 75, 75, 0.3);
        border-left: 6px solid #ff4b4b;
        border-radius: 12px;
        color: #ff4b4b;
        text-align: center;
        margin-top: 20px;
        box-shadow: 0 4px 15px rgba(255, 75, 75, 0.1);
        animation: slideIn 0.4s ease-out;
    }
    
    .result-ham {
        padding: 20px;
        background: rgba(9, 171, 59, 0.1);
        border: 1px solid rgba(9, 171, 59, 0.3);
        border-left: 6px solid #09ab3b;
        border-radius: 12px;
        color: #09ab3b;
        text-align: center;
        margin-top: 20px;
        box-shadow: 0 4px 15px rgba(9, 171, 59, 0.1);
        animation: slideIn 0.4s ease-out;
    }

    .result-title {
        font-size: 1.8rem;
        font-weight: 800;
        margin-bottom: 5px;
    }
    
    .result-text {
        font-size: 1rem;
        opacity: 0.9;
    }

    @keyframes slideIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
</style>
""", unsafe_allow_html=True)

ps = PorterStemmer()

def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)

    y = []
    for i in text:
        if i.isalnum():
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)

# Load the models
try:
    tfidf = pickle.load(open('vectorizer.pkl','rb'))
    model = pickle.load(open('model.pkl','rb'))
except Exception as e:
    st.error("Error loading models. Please ensure vectorizer.pkl and model.pkl exist.")
    st.stop()

# Header Area
st.markdown("<h1>🛡️ SMS Spam Detector</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Powered by Machine Learning & Natural Language Processing</p>", unsafe_allow_html=True)

# Main UI
st.write("")
input_sms = st.text_area("Enter your message below to check if it's safe:", height=160, placeholder="e.g., 'Congratulations! You've won a $1000 gift card...'")

if st.button('Analyze Message'):
    if not input_sms.strip():
        st.warning("⚠️ Please enter a message to analyze.")
    else:
        with st.spinner('Analyzing patterns...'):
            # 1. preprocess
            transformed_sms = transform_text(input_sms)
            # 2. vectorize
            vector_input = tfidf.transform([transformed_sms])
            # 3. predict
            result = model.predict(vector_input)[0]
            
            # 4. Display
            if result == 1:
                st.markdown("""
                    <div class='result-spam'>
                        <div class='result-title'>🚨 SPAM DETECTED</div>
                        <div class='result-text'>Be careful, this message looks like unsolicited or malicious content.</div>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                    <div class='result-ham'>
                        <div class='result-title'>✅ SAFE MESSAGE</div>
                        <div class='result-text'>This message appears to be safe and legitimate.</div>
                    </div>
                """, unsafe_allow_html=True)
