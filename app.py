import streamlit as st
import pyttsx3
import tempfile
import os

# ---------- Page Setup ----------
st.set_page_config(page_title="Text to Voice", layout="centered")

# ---------- Remove Streamlit default top menu, footer, & deploy button ----------
hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}    
header {visibility: hidden;}        
footer {visibility: hidden;}        
.block-container {padding-top: 0.5rem;}

</style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)


# ---------- Custom Stylish UI ----------
st.markdown("""
<style>

body {
    background: linear-gradient(135deg, #6a11cb, #2575fc);
}



.stTextArea textarea {
    height: 180px !important; 
    font-size: 16px !important;
    border-radius: 10px !important;
    padding: 12px !important;
}

.stButton>button {
    width: 100%;
    padding: 12px;
    border-radius: 10px;
    background: #6a11cb;
    color: white;
    font-size: 18px;
    border: none;
}

.stButton>button:hover {
    background: #5010a8;
}

h1 {
    text-align: center;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------- UI ----------
st.markdown("<div class='main-container'>", unsafe_allow_html=True)

st.title("Text2Tone – AI-Powered Speech Generator")

text = st.text_area("Enter your text:", height=180)

convert_btn = st.button("Convert to Text2Tone")


# ---------- Generate Audio ----------
def generate_voice(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)
    engine.setProperty("volume", 1.0)

    fd, path = tempfile.mkstemp(suffix=".wav")
    os.close(fd)

    engine.save_to_file(text, path)
    engine.runAndWait()

    with open(path, "rb") as f:
        wav_data = f.read()

    os.remove(path)
    return wav_data, "audio/wav"


# ---------- Convert Action ----------
if convert_btn:
    if not text.strip():
        st.error("⚠ Please enter text!")
    else:
        with st.spinner("Generating audio..."):
            audio, mime = generate_voice(text)
            st.success("Audio Ready ")
            st.audio(audio, format=mime)

            st.download_button(
                "⬇ Download Audio",
                audio,
                file_name="voice.wav",
                mime=mime
            )

st.markdown("</div>", unsafe_allow_html=True)
