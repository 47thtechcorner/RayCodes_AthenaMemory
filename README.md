# Athena Persistent Memory System

Athena is equipped with a persistent local SQLite session bank, enabling instant cross-session context recall.

## Stack
- **Model**: `llama3.2:1b` (via Ollama)
- **Database**: SQLite (Local persistent storage)
- **Language**: Python 3.x

## Installation
1. Install [Ollama](https://ollama.ai/).
2. Pull the model: `ollama pull llama3.2:1b`.
3. Install Python dependencies:
   ```bash
   pip install ollama
   ```
4. Run the memory test:
   ```bash
   python memory.py
   ```

## Athena Library & Framework
This project uses the official `athena-agent` library from `winstonkoh87/Athena-Public`. Unlike a simple SQLite tool, this library provides a complete **Cognitive Augmentation Layer**:

1. **Session Management**: Uses `athena.sessions` to create structured, persistent Markdown logs.
2. **Context Compression**: Automatically compresses session history for long-term recall.
3. **Fact Indexing**: Injected facts via `append_checkpoint` are indexed into the `.context` directory.

### Demo Usage
Run the following to see the library in action:
```bash
python athena_demo.py
```

## Features
- **Library Integration**: Direct usage of `athena.sessions` and `athena.core` modules.
- **Instant Recall**: Facts injected into the Athena workspace are immediately accessible.
- **Cross-Session Persistence**: Managed via the official Athena directory structure (`.agent`, `.context`).
