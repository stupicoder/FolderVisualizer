import os
import sys
import webbrowser

def get_file_count(path):
    """Recursively counts the total number of files in a directory."""
    count = 0
    try:
        for item in os.listdir(path):
            if item == '.git':
                continue
            item_path = os.path.join(path, item)
            if os.path.isdir(item_path):
                count += get_file_count(item_path)
            else:
                count += 1
    except (FileNotFoundError, PermissionError):
        pass
    return count

def generate_html_tree(path):
    """Generates the HTML list for a given directory path."""
    html = ''
    try:
        items = [item for item in os.listdir(path) if item != '.git']
        dirs = sorted([d for d in items if os.path.isdir(os.path.join(path, d))])
        files = sorted([f for f in items if os.path.isfile(os.path.join(path, f))])
        
        for d in dirs:
            dir_path = os.path.join(path, d)
            file_count = get_file_count(dir_path)
            html += f'<li><span class="caret">{d} ({file_count} files)</span>'
            html += '<ul class="nested">'
            html += generate_html_tree(dir_path)
            html += '</ul></li>'
            
        for f in files:
            html += f'<li>{f}</li>'
            
    except (FileNotFoundError, PermissionError) as e:
        html += f"<li>Error: Could not access {path}. Reason: {e}</li>"
    return html

def create_html_file(path, output_filename=None):
    """Creates the final HTML file for a single directory view."""
    abs_path = os.path.abspath(path)
    root_folder_name = os.path.basename(abs_path)
    
    if output_filename is None:
        output_filename = f"{root_folder_name}_tree.html"
        
    total_files = get_file_count(abs_path)
    tree_html = generate_html_tree(abs_path)
    
    try:
        with open('template.html', 'r', encoding='utf-8') as f:
            html_template = f.read()
    except FileNotFoundError:
        print("Error: template.html not found. Please make sure the template file is in the same directory.")
        return

    # Temporarily replace placeholders to protect them from escaping
    html_template = html_template.replace('{root_folder_name}', 'ROOT_FOLDER_NAME_PLACEHOLDER')
    html_template = html_template.replace('{total_files}', 'TOTAL_FILES_PLACEHOLDER')
    html_template = html_template.replace('{tree_html}', 'TREE_HTML_PLACEHOLDER')

    # Escape all other curly braces for CSS/JS
    html_template = html_template.replace('{', '{{').replace('}', '}}')

    # Restore the placeholders
    html_template = html_template.replace('ROOT_FOLDER_NAME_PLACEHOLDER', '{root_folder_name}')
    html_template = html_template.replace('TOTAL_FILES_PLACEHOLDER', '{total_files}')
    html_template = html_template.replace('TREE_HTML_PLACEHOLDER', '{tree_html}')

    html_content = html_template.format(
        root_folder_name=root_folder_name,
        total_files=total_files,
        tree_html=tree_html
    )

    try:
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"HTML file '{output_filename}' created successfully.")
        webbrowser.open(os.path.abspath(output_filename))
    except IOError as e:
        print(f"Error writing to file {output_filename}: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_path = sys.argv[1]
    else:
        target_path = input("Enter the directory path to scan: ")

    if os.path.isdir(target_path):
        create_html_file(target_path)
    else:
        print(f"Error: Invalid directory path provided: '{target_path}'")
