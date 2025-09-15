import os
import chardet


def generate_text_from_files(root_folder, file_extensions, output_file):
    """
    Recursively search the specified folder for files with specific extensions
    and output their contents into a single text file.

    :param root_folder: Path of the folder to start searching
    :param file_extensions: List of file extensions to target (e.g. ['py', 'txt'])
    :param output_file: Path of the output text file
    """
    with open(output_file, 'w', encoding="utf-8") as output_file:
        for root, _, files in os.walk(root_folder):
            # Sort by extension and filename
            files = sorted(files, key=lambda x: (os.path.splitext(x)[1], x))
            for file in files:
                if any(file.endswith(ext) for ext in file_extensions):
                    file_path = os.path.join(root, file)

                    # Detect file encoding
                    with open(file_path, 'rb') as f:
                        raw_data = f.read()
                        result = chardet.detect(raw_data)
                        encoding = result['encoding']

                    # Read file using detected encoding
                    with open(file_path, 'r', encoding=encoding, errors='replace') as f:
                        content = f.read()

                    # Skip if file is empty or contains only whitespace
                    if not content.strip():
                        continue

                    relative_path = os.path.relpath(file_path, root_folder)
                    output_file.write(f'=== BEGIN OF {relative_path} ===\n')
                    # Remove trailing newline
                    output_file.write(content.rstrip())
                    output_file.write(f'\n=== END OF {relative_path} ===\n\n')


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description='Output the contents of files with specified extensions into a text file.')
    parser.add_argument('root_folder', type=str,
                        help='Path of the folder to start searching')
    parser.add_argument('file_extensions', type=str, nargs='+',
                        help='File extensions to target (e.g. py txt)')
    parser.add_argument('--output_file', type=str, default=None,
                        help='Path of the output text file (if not specified, uses the name of root_folder)')

    args = parser.parse_args()

    if args.output_file is None:
        if args.root_folder in ['.', './']:
            parent_dir = os.path.dirname(os.getcwd())
            args.output_file = os.path.join(
                parent_dir, os.path.basename(os.getcwd()) + '.txt')
        else:
            args.output_file = os.path.basename(
                os.path.normpath(args.root_folder)) + '.txt'

    generate_text_from_files(
        args.root_folder, args.file_extensions, args.output_file)


if __name__ == "__main__":
    main()
