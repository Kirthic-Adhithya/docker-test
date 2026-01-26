from pathlib import Path

current_dir = Path.cwd()
current_file = Path(__file__).name

for filename in current_dir.iterdir():
    if filename.name == current_file:
        continue


    print(f"    -{filename.name}")

    if filename.is_file():
        content = filename.read_text(encoding = 'utf-8')
        print(f"    Contents: {content}")