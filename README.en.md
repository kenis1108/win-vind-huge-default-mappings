# win-vind Default Keymapping Compilation Tool

[中文](README.md) | English

## Project Overview

This Python script compiles all default key mappings for [win-vind](https://github.com/pit-ray/win-vind), a Vim-style input device driver for Windows.

The official documentation records default mappings incrementally across five win-vind versions (tiny, small, normal, big, huge) — getting a full huge-version keymap means switching between five documents. This script fetches the mappings from all versions, merges them by heading, and produces one complete keymap equivalent to the huge version.

## Key Features

1. Extracts default key mappings for all versions from the win-vind official documentation.
2. Merges table data under identical titles (h2 and h3).
3. Adds a `source_type` column to each table, identifying the data source (tiny, small, normal, big, huge).
4. Groups merged data by h2 titles and generates separate Markdown files.
5. Implements error handling and retry mechanisms to improve retrieval reliability.
6. Performs data integrity checks to ensure no rows are omitted.

## Usage

1. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

2. Run the script:

```bash
python get_keymap.py
```

3. The script creates an `output_md_files` folder in the current directory containing Markdown files grouped by h2 titles.

## Important Notes

- The script waits 20 seconds between each URL request to avoid overloading the server.
- On network errors it retries up to 3 times, with a 10-second interval between retries.
- Special characters (such as `<`, `>`, `|`) in the generated Markdown files are escaped so the tables render correctly.

## Output

- Multiple Markdown files, one per main h2 title.
- Each file contains the relevant h3 subsections and their key mapping tables.
- Tables include an extra `source_type` column indicating which win-vind version a row comes from.

Generated files in `output_md_files/`:

- [Command Mode](output_md_files/Command_Mode.md)
- [Edit Mode](output_md_files/Edit_Mode.md)
- [GUI Normal Mode](output_md_files/GUI_Normal_Mode.md)
- [Insert Mode](output_md_files/Insert_Mode.md)
- [Resident Mode](output_md_files/Resident_Mode.md)
- [Visual Mode](output_md_files/Visual_Mode.md)

## Note

The script only fetches and merges data; it contains none of win-vind's own code. For what each mapping means and how versions differ, see the [official win-vind documentation](https://pit-ray.github.io/win-vind/).
