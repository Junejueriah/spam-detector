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
    pred=model.predict(vec.transform([clean(msg)]))[0]
    if pred==1:
        st.error('Spam')
    else:
        st.success('Not spam')