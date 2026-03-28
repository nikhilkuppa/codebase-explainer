from repo_traverser import traverse_repo
from doc_generator import generate_readmes
from flowchart_generator import attach_flowcharts_to_readmes

if __name__ == "__main__":
    repo_path = "/Users/nikhilkuppa/Documents/sleepiz_gitlab"
    folder_data, all_summaries = traverse_repo(repo_path)
    generate_readmes(folder_data, all_summaries, repo_path)
    attach_flowcharts_to_readmes(folder_data)
