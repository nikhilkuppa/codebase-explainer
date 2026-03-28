import google.generativeai as genai
from utils import write_readme
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Access variables
GEMINI_API = os.getenv("GEMINI_API")
genai.configure(api_key=GEMINI_API)
model = genai.GenerativeModel('gemini-2.0-flash-lite')

def prompt_gemini_for_readme(title, context, scope, connections=None):
    prompt = f"""
You are a code documentation assistant. Write a README-style summary for a {scope} titled **{title}**.

Context:
{context[:4000]}

Include:
1. Purpose of this {scope}
2. Key components
3. How it connects to the rest {f"(related: {connections})" if connections else ""}
4. When and why to use it
5. Mermaid flowchart if it's a file or project
"""
    response = model.generate_content(prompt)
    return response.text

def generate_readmes(folder_data, all_summaries, root_path):
    # File-level
    for folder, files in folder_data.items():
        for file, summary in files:
            content = prompt_gemini_for_readme(
                file, summary['doc'], "file"
            )
            write_readme(folder, content, f"README_{file}.md")

    # Folder-level
    for folder, files in folder_data.items():
        context = "\n".join(
            f"{f} - functions: {', '.join(s['functions'])}, classes: {', '.join(s['classes'])}"
            for f, s in files
        )
        content = prompt_gemini_for_readme(
            os.path.basename(folder), context, "folder"
        )
        write_readme(folder, content)

    # Project-level
    context = "\n".join(
        f"{f} - functions: {', '.join(s['functions'])}, classes: {', '.join(s['classes'])}"
        for f, s in all_summaries.items()
    )
    content = prompt_gemini_for_readme(
        os.path.basename(root_path), context, "project"
    )
    write_readme(root_path, content)
