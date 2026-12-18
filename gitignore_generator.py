import argparse, sys
TEMPLATES = {
 "python": ["__pycache__/","*.py[cod]",".venv/","venv/","*.egg-info/","dist/","build/",".pytest_cache/"],
 "node": ["node_modules/","npm-debug.log*","dist/",".next/","coverage/"],
 "macos": [".DS_Store","._*",".Spotlight-V100"],
 "windows": ["Thumbs.db","Desktop.ini","$RECYCLE.BIN/"],
 "vscode": [".vscode/*","!.vscode/extensions.json","*.code-workspace"],
 "env": [".env",".env.*","!.env.example"],
}
def generate(names):
    seen, sections = set(), []
    for name in names:
        key = name.lower()
        if key not in TEMPLATES: raise ValueError(f"unknown template: {name} (have: {', '.join(sorted(TEMPLATES))})")
        lines = [l for l in TEMPLATES[key] if l not in seen]
        seen.update(lines)
        sections.append(f"# {key}\n" + "\n".join(lines))
    return "\n\n".join(sections) + "\n"
def main(argv=None):
    p = argparse.ArgumentParser(description="Generate .gitignore")
    p.add_argument("templates", nargs="+"); p.add_argument("-o", "--output")
    a = p.parse_args(argv)
    result = generate(a.templates)
    if a.output: open(a.output, "w", encoding="utf-8").write(result)
    else: sys.stdout.write(result)
    return 0
if __name__ == "__main__": raise SystemExit(main())
