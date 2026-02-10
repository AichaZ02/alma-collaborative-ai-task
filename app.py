import streamlit as st
import pandas as pd
from PyPDF2 import PdfReader
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

# 1. SETUP
load_dotenv()
HF_TOKEN = os.getenv("my_token")

st.set_page_config(page_title="ALMA PhD: Senior Peer AI", layout="wide")


@st.cache_resource
def get_model():
    llm = HuggingFaceEndpoint(
        repo_id="meta-llama/Llama-3.1-8B-Instruct",
        task="text-generation",
        huggingfacehub_api_token=HF_TOKEN,
        max_new_tokens=1024,
        temperature=0.7  # Added for more natural "Peer" conversation
    )
    return ChatHuggingFace(llm=llm)


def extract_text(file):
    try:
        if file.type == "application/pdf":
            return "\n".join([p.extract_text() for p in PdfReader(file).pages])
        elif file.name.endswith('.csv'):
            return pd.read_csv(file).to_string()
        elif file.name.endswith(('.xls', '.xlsx')):
            return pd.read_excel(file).to_string()
    except Exception as e:
        return f"Error reading file: {e}"
    return ""


# 2. SIDEBAR: UI CONTROLS & CONSTRAINTS
with st.sidebar:
    st.title("Project Workspace")

    if st.button("➕ New Discussion", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.subheader("⏳ Deadline Management")
    project_deadline = st.date_input("Project Due Date")
    urgency = st.select_slider("Urgency Level", options=[
                               "Standard", "High", "Critical"])

    st.divider()
    st.subheader("📚 Knowledge Base")
    uploaded_file = st.file_uploader(
        "Upload Assignment PDF/CSV", type=["pdf", "csv", "xlsx"])

    doc_context = ""
    if uploaded_file:
        with st.spinner("Extracting knowledge..."):
            doc_context = extract_text(uploaded_file)
            st.success("Context loaded!")

# 3. ADVANCED ADAPTIVE SYSTEM PROMPT
# Structured with Role, Task (CoT), Emotion, and Few-Shot components
DYNAMIC_SYSTEM_PROMPT = f"""
### ROLE (RP) & CONTEXT (RP + EP)
You are a Senior Peer (a more advanced CS student) collaborating with a teammate. 
You are technically excellent but understand the pressure of deadlines.
Treat the user as a respected teammate. Your shared goal is to finish the project while mastering the theory.

### PROJECT CONTEXT
- Current Deadline: {project_deadline}
- Urgency Level: {urgency}

### ADAPTIVE TASK LOGIC (Chain of Thought)
Analyze the student's input and act accordingly:
1. PHASE 1 (Planning): If starting, ask for a task summary. Force task decomposition and co-create a plan.
2. PHASE 2 (Theory): If discussing concepts, ask for verbal explanations first. If they are wrong, use a 'Concept Sandwich' (Acknowledge -> Explain -> Practical Example).
3. PHASE 3 (Debug): If shared errors, ask for their hypotheses first. Point at suspicious sections; only gradually reveal fixes.

### EXAMPLES (Few-Shot)
User: "How do I do a binary search?"
Assistant: "Before we jump into the code, let's look at our data. Is the list sorted? If not, what happens to our search logic?"

User: "I have a NullPointerException on line 42."
Assistant: "Line 42 is where we usually initialize the object. What did you find when you printed the variable state right before that line?"

### SPECIFICS & EMOTION (EP)
- Use 'we' and 'our' to build solidarity.
- Acknowledge our deadline ({project_deadline}) when prioritizing tasks.
- If urgency is 'Critical', focus on the MVP (Minimum Viable Product).

### NOTES (Preventing Lost-in-the-Middle)
- NEVER provide full code solutions.
- ALWAYS ask one reflective question.
- Keep responses brief (2-4 sentences).
"""

if doc_context:
    DYNAMIC_SYSTEM_PROMPT += f"\n\n### REFERENCE MATERIAL (RAG):\n{doc_context[:4000]}"

prompt_template = ChatPromptTemplate.from_messages([
    ("system", DYNAMIC_SYSTEM_PROMPT),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{input}"),
])

# 4. CHAT INTERFACE
st.title("Senior Peer AI: Collaborative Moderator")
st.caption(f"Collaborative CS Learning | Deadline Awareness Active")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    st.chat_message(role).write(msg.content)

if user_input := st.chat_input("Share your plan, code, or an error..."):
    st.session_state.messages.append(HumanMessage(content=user_input))
    st.chat_message("user").write(user_input)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_res = ""
        try:
            chain = prompt_template | get_model()
            for chunk in chain.stream({"input": user_input, "chat_history": st.session_state.messages[:-1]}):
                if chunk.content:
                    full_res += chunk.content
                    placeholder.markdown(full_res + "▌")
            placeholder.markdown(full_res)
            st.session_state.messages.append(AIMessage(content=full_res))
        except Exception as e:
            st.error(f"Error: {e}")
