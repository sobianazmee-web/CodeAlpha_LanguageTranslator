import streamlit as st
import requests

from translator import MAX_TEXT_LENGTH, TranslationError, translate_text

LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Urdu": "ur",
    "Tamil": "ta",
    "French": "fr",
    "Spanish": "es",
}

st.set_page_config(page_title="Language Translation Tool")

st.title("Language Translation Tool")
st.write("Translate text into different languages.")

text = st.text_area(
    "Enter text to translate",
    placeholder="Type your text here...",
    height=150
)

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("From", list(LANGUAGES.keys()))

with col2:
    target = st.selectbox(
        "To", list(LANGUAGES.keys()), index=1
    )

if "translated" not in st.session_state:
    st.session_state.translated = ""

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")

    elif len(text) > MAX_TEXT_LENGTH:
        st.warning(
            f"Please enter no more than {MAX_TEXT_LENGTH} characters."
        )

    elif source == target:
        st.warning("Please choose different languages.")

    else:
        try:
            st.session_state.translated = translate_text(
                text,
                LANGUAGES[source],
                LANGUAGES[target],
            )
            st.success("Translation completed!")

        except requests.exceptions.Timeout:
            st.error("The translation service took too long to respond.")

        except requests.exceptions.RequestException:
            st.error(
                "Cannot connect to the translation service. "
                "Check your internet connection and try again."
            )

        except TranslationError as error:
            st.error(str(error))

st.subheader("Translated Text")

st.text_area(
    "Your translated text will appear here",
    value=st.session_state.translated,
    height=150,
    disabled=True
)

if st.button("Clear"):
    st.session_state.translated = ""
    st.rerun()