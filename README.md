# AI Video Assistant

An AI-powered application that converts YouTube videos and audio into meaningful, structured insights. It generates transcripts, summaries, action items, key decisions, and answers questions based on video content.

## Features

- **Video Download:** Extract audio from YouTube videos using yt-dlp.
- **Audio Processing:** Convert and split audio into manageable chunks using FFmpeg and Pydub.
- **Speech-to-Text:** Generate transcripts using OpenAI Whisper and Sarvam AI.
- **AI Summarization:** Generate concise summaries using Mistral through Ollama.
- **Information Extraction:** Extract action items, key decisions, and open questions.
- **Question Answering (RAG):** Ask questions about video content using LangChain and ChromaDB.
- **Interactive Interface:** Use the application through a Streamlit web interface.

## Tech Stack

- Python
- Streamlit
- OpenAI Whisper
- Sarvam AI
- Ollama (Mistral)
- LangChain
- ChromaDB
- Hugging Face Embeddings
- yt-dlp
- FFmpeg
- Pydub

## Project Structure

```text
AI Video Assistant/
│
├── app.py
├── main.py
├── requirements.txt
│
├── core/
│   ├── extractor.py
│   ├── rag_engine.py
│   ├── summarize.py
│   ├── transcriber.py
│   └── vector_store.py
│
├── utils/
│   └── audio_processor.py
│
├── downloads/
├── vector_db/
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Video-Assistant
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Install the required external tools:
   - FFmpeg
   - Ollama

5. Download the Mistral model:

```bash
ollama pull mistral
```

6. Configure your Sarvam API key as an environment variable if using Sarvam transcription.

7. Run the application:

```bash
streamlit run app.py
```

## How It Works

1. User provides a YouTube video URL.
2. The application downloads and processes the audio.
3. Whisper or Sarvam AI generates the transcript.
4. Mistral generates a summary and extracts important information.
5. LangChain and ChromaDB create a retrieval system for question answering.
6. Users can ask questions about the video through the Streamlit interface.

## Future Improvements

- Support for more video platforms.
- Faster audio transcription.
- Improved response accuracy.
- Cloud deployment.

## Author

**Rahul Ramteke**
