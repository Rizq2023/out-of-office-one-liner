from pathlib import Path

LINE = "I'm out till Monday, but thanks for writing; urgent? Maya has my laptop, my password, and permission to say no for me."

def validate(line: str) -> str:
    cleaned = " ".join(line.split())
    if cleaned != line:
        raise ValueError("entry must already be one clean line")
    if not cleaned.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must not contain line breaks or tabs")
    if not 1 <= len(line) <= 120:
        raise ValueError("entry length outside gate")
    line.encode("utf-8").decode("utf-8")
    return line

def main() -> None:
    line = validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")
    read_back = output.read_text(encoding="utf-8")
    if read_back != line:
        raise ValueError("read-back mismatch")
    if len(read_back) != len(line):
        raise ValueError("read-back length mismatch")

if __name__ == "__main__":
    main()
