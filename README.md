# K2 Think API CLI Tool

This command-line tool allows you to ask questions about a text file using the K2 Think API.

## Installation

1.  Clone this repository:
    ```bash
    git clone https://github.com/your-username/k2-think-api-tool.git
    cd k2-think-api-tool
    ```

2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

1.  Create a `.env` file by copying the example file:
    ```bash
    cp .env.example .env
    ```

2.  Open the `.env` file and add your K2 Think API key:
    ```
    OPENAI_API_KEY=Your K2 API
    OPENAI_API_BASE="https://llm-api.k2think.ai/v1/"
    OPENAI_MODEL="MBZUAI-IFM/K2-Think"
    ```

## Usage

To use the tool, run the `main.py` script with the path to your text file and your question as arguments:

```bash
python main.py <file_path> "<your_question>"
```

For example:

```bash
python main.py my_document.txt "What is the main idea of this document?"
```
