# gitignore-generator

Generate a .gitignore from built-in templates (Python, Node, macOS, VS Code, and more).

## Features
- Templates: python, node, macos, windows, vscode, env
- Deduplicates repeated lines across templates
- Writes to stdout or .gitignore
- No external dependencies

## Usage

```bash
python3 gitignore_generator.py python vscode env -o .gitignore
python3 gitignore_generator.py --help
```

## Tests

```bash
python3 -m unittest test_gitignore_generator -v
```

## License

MIT
