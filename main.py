import streamlit as st
from groq import Groq

st.title("🤖 Studying AI Assistant 📚")

key = st.text_input(label="🔑 Enter your Groq key:")
client = Groq(api_key=key)
model = "openai/gpt-oss-20b"

col1, col2 = st.columns(2)

subjects = ["🧬 Biology", "⚛️ Physics", "➗ Math", "🧪 Chemistry"]
levels = ["📝 Brief", "📖 Medium", "📚 Detailed"]
tones = ["😊 Friendly", "💼 Professional"]
edu_levels = ["🏫 Elementary", "🧑‍🎓 Junior", "🎓 Senior"]

with col1:

    subject = st.selectbox(label="🟦 Choose a subject:", options=subjects)
    tone = st.selectbox(label="🎭 Choose a tone:", options=tones)

with col2:

    details_level = st.selectbox(label="🔍 Choose details level:", options=levels)
    edu_level = st.selectbox(label="🎫 Choose educational level:", options=edu_levels)


user_question = st.text_area(label="🧠 Enter your question:")

def submit():

        if not user_question:
            return 

        else:

            try:

                response = client.chat.completions.create(
                            model=model,
                            messages=[{"role": "user", "content": user_question + f"\n\nThis is from student in level {edu_level} in {subject} category, answer with {tone} tone and ask with {details_level}, if the question not about the category don't answer and let a message warning him to ask about the subject"}]
                )


                st.header("AI Answer:")
                st.write(response.choices[0].message.content)
            except Exception as error:
                st.error(f"Error: {error}")

if st.button("💡 Get answer"):
    submit()