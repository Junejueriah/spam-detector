import streamlit as st
import joblib
import re

def clean(text):
    text=text.lower()
    text=re.sub(r'[^a-z0-9\s]','', text)
    return text

model=joblib.load('model.pkl')
vec=joblib.load('vec.pkl')

st.title('Spam Message Detector')
st.caption('Detects promotional and scam-style spam. It does not detect threats or abuse.')
msg=st.text_area('Paste a message')

if st.button('Check'):
    if not msg.strip():
        st.warning('Please paste a message first.')
    else:
        X=vec.transform([clean(msg)])
        pred=model.predict(X)[0]
        spam_prob=model.predict_proba(X)[0][1]
        
    if pred==1:
        st.error(f'Spam({spam_prob:.0%}confidence)')
    else:
        st.success(f'Not spam({1-spam_prob:.0%}confidence)')
