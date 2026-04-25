# win-vind Default Keymapping Compilation Tool

[中文版 README](README.zh.md)

## Project Overview

This Python script aims to compile all default key mappings for win-vind. win-vind is a Vim-style input device driver designed for Windows. In the official documentation, default mappings are incrementally recorded across five versions of win-vind (tiny, small, normal, big, huge). The purpose of this script is to integrate the default mappings from all versions, effectively providing a comprehensive set of default mappings equivalent to the huge version, facilitating user learning and usage.

## Key Features

1. Extracts default key mappings for all versions from the win-vind official documentation.
2. Merges table data under identical titles (h2 and h3).
3. Adds a source_type column to each table, identifying the data source (tiny, small, normal, big, huge).
4. Groups merged data by h2 titles and generates separate Markdown files.
5. Implements error handling and retry mechanisms to enhance data retrieval reliability.
6. Performs data integrity checks to ensure no rows are omitted.

## Usage Instructions

1. Ensure the required Python libraries are installed:
   ```
   pip install -r requirements.txt
   ```

2. Run the script:
   ```
   python get_keymap.py
   ```

3. The script will create an `output_md_files` folder in the current directory, containing Markdown files grouped by h2 titles.

## Important Notes

- The script waits 20 seconds between each URL request to avoid overwhelming the server.
- In case of network errors, the script automatically retries up to 3 times, with a 10-second interval between retries.
- Special characters (such as <, >, |) in the generated Markdown files are escaped to ensure proper display.

## Output Results

- The script generates multiple Markdown files, each corresponding to a main h2 title.
- Each Markdown file contains relevant h3 subsections and corresponding key mapping tables.
- Tables include an additional `source_type` column indicating which win-vind version the data comes from.

By using this script, users can more conveniently review and learn all default key mappings for win-vind without needing to switch between different versions of the documentation.

## Generated Markdown Files

Here are the links to the generated Markdown files in the `output_md_files` folder:

- [Command Mode](output_md_files/Command_Mode.md)
- [Edit Mode](output_md_files/Edit_Mode.md)
- [GUI Normal Mode](output_md_files/GUI_Normal_Mode.md)
- [Insert Mode](output_md_files/Insert_Mode.md)
- [Resident Mode](output_md_files/Resident_Mode.md)
- [Visual Mode](output_md_files/Visual_Mode.md)