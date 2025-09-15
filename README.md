# mergefiles

mergefiles is a small command-line tool that collects the contents of files with
specified extensions from a folder (recursively) and writes them into a single
text file.

## Quick start

1. Install requirements or the package:

```bash
# Install the package in editable mode (recommended for development)
cd /path/to/mergefiles
pip install -e .

# Or install normally
pip install .

# Or just install the runtime dependency
pip install -r requirements.txt
```

2. Run the CLI:

```bash
# Merge all .py and .md files under the current directory into a single file
mergefiles . py md

# Specify an output filename
mergefiles /path/to/project py txt --output_file combined.txt
```

## Usage overview

Command syntax:

```text
mergefiles <root_folder> <file_extension> [file_extension ...] [--output_file OUTPUT]
```

- `root_folder`: folder to start searching
- `file_extension`: one or more extensions (without leading dot), e.g.
  `py txt md`
- `--output_file`: optional output filename; by default a `*.txt` named after
  the root folder is created

## Output format

Each included file is wrapped with clear markers showing its relative path, for
example:

```
=== BEGIN OF relative/path/to/file.ext ===
...file content...
=== END OF relative/path/to/file.ext ===
```

## Notes and tips

- The tool uses `chardet` to detect file encodings. Detection may not always be
  perfect; non-decodable bytes are replaced.
- Empty files (or files with only whitespace) are skipped.
- Avoid including large binary files; restrict file extensions to the text file
  types you need.
