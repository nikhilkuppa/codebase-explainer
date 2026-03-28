import argparse
from repo_traverser import traverse_repo
from doc_generator import generate_readmes
from flowchart_generator import attach_flowcharts_to_readmes

def main():
    parser = argparse.ArgumentParser(description="Generate structured documentation for a Python repo using Gemini.")
    parser.add_argument("path", type=str, help="Path to the root of the project")
    args = parser.parse_args()

    print(f"📁 Traversing {args.path}...")
    folder_data, all_summaries = traverse_repo(args.path)

    print("📄 Generating READMEs using Gemini...")
    generate_readmes(folder_data, all_summaries, args.path)

    print("🧭 Attaching Mermaid flowcharts...")
    attach_flowcharts_to_readmes(folder_data)

    print("✅ Documentation complete!")

if __name__ == "__main__":
    main()
