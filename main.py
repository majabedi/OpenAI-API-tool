import os
import openai
from dotenv import load_dotenv

def get_api_credentials():
    """Gets the API key, endpoint, and model from the environment variables."""
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    api_base = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
    model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo-instruct")
    return api_key, api_base, model

def read_text_file(filepath):
    """Reads the content of a text file."""
    try:
        with open(filepath, "r") as f:
            return f.read()
    except FileNotFoundError:
        return None

def main():
    """Main function to run the script."""
    # Get the API key
    api_key, api_base, model = get_api_credentials()
    if not api_key:
        print("Error: OPENAI_API_KEY environment variable not set.")
        return

    # Set the API key for the openai library
    openai.api_key = api_key
    openai.api_base = api_base

    # Get the file path and question from the user
    import argparse
    parser = argparse.ArgumentParser(description="Query a text file with an LLM.")
    parser.add_argument("filepath", help="The path to the text file.")
    parser.add_argument("question", help="The question to ask about the file.")
    args = parser.parse_args()
    filepath = args.filepath
    question = args.question

    # Read the file content
    file_content = read_text_file(filepath)
    if file_content is None:
        print(f"Error: File not found at {filepath}")
        return

    # Create the prompt
    prompt = f"Here is a document:\n\n{file_content}\n\nHere is a question about the document:\n\n{question}"

    # Send the request to the API
    try:
        client = openai.OpenAI(api_key=api_key, base_url=api_base)
        response = client.completions.create(
            model=model,
            prompt=prompt,
            max_tokens=1024,
            n=1,
            stop=None,
            temperature=0.7,
        )
        print(response.choices[0].text.strip())
    except openai.APIError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
