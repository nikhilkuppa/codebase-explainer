from utils import write_readme
import os

def generate_mermaid_flowchart(summary):
    lines = ["```mermaid", "flowchart TD"]
    func_nodes = [f"    {func}()" for func in summary.get("functions", [])]
    class_nodes = [f"    class_{cls}[\"Class: {cls}\"]" for cls in summary.get("classes", [])]
    lines.extend(func_nodes)
    lines.extend(class_nodes)
    lines.append("```")
    return "\n".join(lines)

def attach_flowcharts_to_readmes(folder_data):
    for folder, files in folder_data.items():
        for file, summary in files:
            chart = generate_mermaid_flowchart(summary)
            readme_path = os.path.join(folder, f"README_{file}.md")
            if os.path.exists(readme_path):
                with open(readme_path, 'a', encoding='utf-8') as f:
                    f.write("\n\n### Flowchart\n")
                    f.write(chart)
