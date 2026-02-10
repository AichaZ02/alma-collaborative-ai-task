# **Senior Peer AI: A Collaborative Learning Prototype for CS Education**

This repository contains a research prototype developed for the **ALMA PhD Trial Task**. The application explores how an LLM-driven "Senior Peer" can facilitate high-quality collaborative interactions in Computer Science education, moving away from simple "Answering machine" code generation toward shared problem-solving and pedagogical scaffolding.



## **System Architecture**
---

The system is built on an **Adaptive Scaffolding Framework** that prioritizes student reasoning over technical delivery.

### **1. Technical Stack**

- **UI Framework:** Streamlit (chosen for rapid research prototyping and accessibility).
- **Orchestration:** LangChain (utilizing LCEL and `MessagesPlaceholder` for persistent state-aware memory).
- **Core Model:** Meta-Llama-3.1-8B-Instruct (accessed via Hugging Face Inference API).
- **Knowledge Retrieval:** Retrieval-Augmented Generation (RAG) using `PyPDF2` and `Pandas` for grounding in course-specific documents.

### **2. Design Rationale**

- **Scaffolding & ZPD:** The system implements a phased interaction logic (Planning → Theory → Debugging) to keep the learner in the **Zone of Proximal Development**.
- **Solidarity over Authority:** By adopting a "Senior Peer" persona rather than a "Tutor," the AI utilizes **Emotion Prompting** to build shared goals and reduce the power imbalance often found in educational AI.
- **Constraint Injection:** Real-world stressors (deadlines and urgency) are injected directly into the system prompt, allowing the AI to dynamically adapt its pedagogical strategy.



## **Setup & Execution**
---

### **1. Prerequisites**

- Python 3.9+
- A Hugging Face account and API Token.

### **2. Model Access (IMPORTANT)**

This project uses **Llama-3.1-8B-Instruct**.

- **Note:** This is a **gated model**. You must request access at [meta-llama/Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) before the app can run.
- **Alternative:** For immediate testing without gating, the `repo_id` in `app.py` can be changed to `HuggingFaceH4/zephyr-7b-beta`.

### **3. Installation**

```bash
git clone [https://github.com/AichaZ02/alma-collaborative-ai-task.git](https://github.com/AichaZ02/alma-collaborative-ai-task.git)
cd alma-collaborative-ai-task
pip install -r requirements.txt
```
### **4. Configuration**
- Create a `.env` file in the root directory.
- Add your token: `my_token=hf_your_actual_token_here`  
   *(Refer to `.env.example` for the required format).*

### **5. Run the Application**
```bash
streamlit run app.py
```


## **Evaluation & Methodology**
---

The effectiveness of this prototype is evaluated based on its ability to prevent "Accept/Reject" behavior patterns. It achieves this through:

* **Reflective Questioning:** Forcing the user to verbalize logic before receiving hints.
* **Task Decomposition:** Refusing to solve entire blocks of code in favor of modular planning.
* **Common Grounding:** Using shared documents (via RAG) to ensure both student and AI are aligned on assignment specificities.

---
**Author:** Aicha Zouhair
