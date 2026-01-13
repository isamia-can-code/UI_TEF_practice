import streamlit as st
import re

# --- Page Configuration ---
st.set_page_config(page_title="TEF Writing Practice", layout="centered")

# --- Custom CSS ---
st.markdown("""
    <style>
    .stButton > button {
        width: 100%;
        border-radius: 5px;
        height: 2.5em;
        font-weight: bold;
    }
    .question-box {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #ff4b4b;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Initialize Session State ---
if 'question_text' not in st.session_state:
    st.session_state.question_text = ""

if 'essay_input' not in st.session_state:
    st.session_state.essay_input = ""

# Function to add character to the text
def add_char(char):
    st.session_state.essay_input += char

# --- 1. Question Section ---
st.subheader("📌 Sujet de l'examen (Question)")
st.session_state.question_text = st.text_area(
    "Paste the exam prompt here:",
    value=st.session_state.question_text,
    height=150,
    placeholder="Exemple: Vous avez lu un article affirmant que le télétravail est mauvais pour la cohésion sociale. Écrivez une lettre au journal pour exprimer votre désaccord..."
)

st.divider()

# --- 2. Character Buttons ---
st.write("Click to insert:")
char_list_1 = ['é', 'à', 'è', 'ù', 'â', 'ê', 'î', 'ô', 'û']
char_list_2 = ['ë', 'ï', 'ç', 'œ', 'É', 'À', 'È', 'Ç', 'Œ']

cols1 = st.columns(len(char_list_1))
for i, char in enumerate(char_list_1):
    if cols1[i].button(char):
        add_char(char)

cols2 = st.columns(len(char_list_2))
for i, char in enumerate(char_list_2):
    if cols2[i].button(char):
        add_char(char)

# --- 3. Essay Writing Area ---
st.subheader("✍️ Votre Réponse")
essay_text = st.text_area(
    "Write your response below:",
    value=st.session_state.essay_input,
    height=400,
    key="essay_area",
    placeholder="Commencez à écrire ici..."
)

# Sync the manual typing with the session state
st.session_state.essay_input = essay_text

# --- 4. Word Count Logic ---
# Counts words based on whitespace
words = re.findall(r'\S+', st.session_state.essay_input)
word_count = len(words)

# --- 5. Bottom Stats & Actions ---
col_count, col_clear = st.columns([4, 1])

with col_count:
    if word_count == 0:
        st.info("Word Count: 0")
    elif word_count < 80:
        st.subheader(f"Word Count: :orange[{word_count}] (Target: 80+ for Section A)")
    elif 80 <= word_count <= 250:
        st.subheader(f"Word Count: :green[{word_count}] (Ideal Range)")
    else:
        st.subheader(f"Word Count: :red[{word_count}] (Very long for Section A/B)")

with col_clear:
    if st.button("Clear Essay"):
        st.session_state.essay_input = ""
        st.rerun()

st.caption("Tip: Press **Ctrl + Enter** to refresh the word count while you type.")