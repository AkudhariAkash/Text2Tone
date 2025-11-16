import streamlit as st
from gtts import gTTS
import tempfile
import os

# ---------- Page Setup ----------
st.set_page_config(page_title="Text to Voice", layout="centered")

# ---------- Remove Streamlit default top menu, footer ----------
hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}    
header {visibility: hidden;}        
footer {visibility: hidden;}        
.block-container {padding-top: 0.5rem;}
</style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)


# ---------- Custom UI ----------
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
st.title("Text2Tone – AI-Powered Speech Generator")

text = st.text_area("Enter your text:", height=180)
convert_btn = st.button("Convert to Tone")


# ---------- Generate Audio (gTTS) ----------
def generate_voice_gtts(text):
    tts = gTTS(text=text, lang='en')

    # Create temporary file safely (for Windows + Render)
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    temp_path = temp_file.name
    temp_file.close()   # CLOSE FILE → prevents WinError 32

    # Save audio to file
    tts.save(temp_path)

    # Read audio
    with open(temp_path, "rb") as f:
        audio_data = f.read()

    # Delete temp file
    os.remove(temp_path)

    return audio_data, "audio/mp3"


# ---------- Convert Action ----------
if convert_btn:
    if not text.strip():
        st.error("⚠ Please enter text!")
    else:
        with st.spinner("Generating audio..."):
            audio, mime = generate_voice_gtts(text)
            st.success("Converted Successfully")
            st.audio(audio, format=mime)

            st.download_button(
                "⬇ Download Audio",
                audio,
                file_name="voice.mp3",
                mime=mime
            )
