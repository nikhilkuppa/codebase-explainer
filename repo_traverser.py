import os
import ast
from collections import defaultdict

def extract_code_structure(file_path):
    summary = {'functions': [], 'classes': [], 'doc': '', 'imports': []}
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            summary['doc'] = content
            tree = ast.parse(content)
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    summary['functions'].append(node.name)
                elif isinstance(node, ast.ClassDef):
                    summary['classes'].append(node.name)
                elif isinstance(node, ast.Import):
                    summary['imports'] += [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        summary['imports'].append(node.module)
    except Exception as e:
        summary['error'] = str(e)
    return summary

def traverse_repo(repo_path):
    folder_data = defaultdict(list)
    all_summaries = {}

    for folder, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith('.py'):
                full_path = os.path.join(folder, file)
                summary = extract_code_structure(full_path)
                folder_data[folder].append((file, summary))
                all_summaries[full_path] = summary
    return folder_data, all_summaries
