Of course. Here is a simpler, more direct `README.md` file for your project.

-----

# LLM Playground

A simple web application built with Streamlit to chat with Hugging Face language models.

-----

## Features

  * Chat with a Large Language Model in real-time.
  * Select between different Mistral models.
  * Clear the conversation history.
  * Export your chat to a `.txt` file.

-----

## How to Run

**1. Install Dependencies**

First, install the necessary Python packages.

```bash
pip install -r requirements.txt
```

**2. Add Your API Key**

Create a file named `.env` in the same directory and add your Hugging Face API token.

```
HUGGING_FACE="hf_YourSecretTokenHere"
```

**3. Run the App**

Launch the Streamlit application from your terminal.

```bash
streamlit run app.py
```