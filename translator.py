import streamlit as st
from googletrans import Translator
from gtts import gTTS
import os

# ---------------- Page Setup ----------------
st.set_page_config(page_title="🌍 Language Translator", page_icon="🌐", layout="centered")

# ---------------- Header ----------------
st.markdown("<h1 style='text-align: center; color: #2E8B57;'>🌍 Language Translation App</h1>", unsafe_allow_html=True)
st.write("Translate text between multiple languages and even listen to the result!")

# Initialize Translator
translator = Translator()

# ---------------- Input Section ----------------
input_text = st.text_area("✍ Enter text to translate:", height=150)

# Supported Languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Marathi": "mr",
    "Japanese": "ja"
}

# Language selection
col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("🌐 Source Language:", list(languages.keys()), index=0)
with col2:
    target_lang = st.selectbox("🌐 Target Language:", list(languages.keys()), index=1)

# ---------------- Translate Button ----------------
if st.button("🔁 Translate Now"):
    if input_text.strip() == "":
        st.warning("⚠ Please enter text to translate!")
    else:
        try:
            # Perform Translation
            result = translator.translate(input_text, src=languages[source_lang], dest=languages[target_lang])
            translated_text = result.text

            st.success("✅ Translation Successful!")
            st.text_area("🎯 Translated Output:", translated_text, height=150)

            # ✅ Copy Text Section
            st.code(translated_text, language="text")
            st.caption("📋 You can copy the translated text above.")

            # ✅ Text-to-Speech Section
            if st.button("🔊 Listen to Translation"):
                try:
                    tts = gTTS(translated_text, lang=languages[target_lang])
                    audio_file = "audio.mp3"
                    tts.save(audio_file)

                    # Play audio in Streamlit
                    audio_bytes = open(audio_file, "rb").read()
                    st.audio(audio_bytes, format="audio/mp3")

                    # Delete after playing to avoid file clutter
                    os.remove(audio_file)
                except Exception as e:
                    st.error(f"🔈 Text-to-speech error: {str(e)}")

        except Exception as e:
            st.error(f"❌ Translation error: {str(e)}")

# ---------------- Footer ----------------
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>💡 Developed using <b>Python</b> & <b>Streamlit</b></p>", unsafe_allow_html=True)
