import os

def write_readme(path, content, filename="README.md"):
    with open(os.path.join(path, filename), 'w', encoding='utf-8') as f:
        f.write(content)
