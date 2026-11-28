# LangChain Prompts

Practice examples on prompts in LangChain, built while learning LLM applications.

## What's inside
- `chatbot.py`: terminal chatbot that remembers conversation history using SystemMessage, HumanMessage and AIMessage
- `prompt_ui.py`: Streamlit app that uses a PromptTemplate to build dynamic prompts

## Setup
1. Clone the repo and install dependencies:
   pip install -r requirements.txt
2. Create a `.env` file with your key:
   OPENAI_API_KEY=your_key_here

## Run
- Chatbot: `python chatbot.py`
- Streamlit app: `streamlit run prompt_ui.py`

- `EmbeddingModels/`: OpenAI and Hugging Face embeddings, and document similarity