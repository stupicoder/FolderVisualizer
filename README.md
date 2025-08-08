# Folder Structure Visualizer

This Python script generates an interactive HTML file that visualizes the structure of a specified directory. It also allows for comparing two directory structures by loading previously generated HTML files.

## Features

- **Interactive Tree View:** Expand and collapse folders to explore the directory structure.
- **Directory Comparison:** Compare the current directory structure with a previously saved one to see additions and removals.
- **Dark/Light Mode:** Automatically detects the system's preferred color scheme and provides a manual toggle switch.
- **Search Functionality:** Search for specific files or folders within each tree view.
- **Filter Options:**
    - **Hide Empty Folders:** Option to hide folders that contain no files.
    - **Show Differences Only:** In comparison view, filter to show only the files and folders that were added or removed.
- **Modern UI:** Clean and intuitive interface based on Material Design principles.

## How to Use

### Prerequisites

- Python 3.x

### Running the Script

1.  **Clone the repository or download the files.**
    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  **Run the script from your terminal.**
    You can provide the directory path as an argument:
    ```bash
    python folder_visualizer.py /path/to/your/directory
    ```
    Or, run the script without arguments and enter the path when prompted:
    ```bash
    python folder_visualizer.py
    ```

3.  **View the result.**
    The script will generate an HTML file (e.g., `directory_name_tree.html`) in the same folder and automatically open it in your default web browser.

## Files

- `folder_visualizer.py`: The main Python script that generates the HTML file.
- `template.html`: The HTML template used by the Python script to create the output. This file must be in the same directory as the script.

## Feature Details

### Comparison

1.  Generate an HTML file for a directory.
2.  Later, generate another HTML file for the same (or a different) directory.
3.  In the newly opened HTML page, click the "Choose File" button in the "Compare with another Tree HTML" section.
4.  Select the previously generated HTML file.
5.  Click "Compare".
    - The right-hand panel ("Comparison") will load the selected tree.
    - **Added files/folders** will be highlighted in green.
    - **Removed files/folders** will be highlighted in red with a strikethrough.