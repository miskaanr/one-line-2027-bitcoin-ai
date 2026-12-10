"""Write one honest, checkable prediction about Bitcoin and AI in 2027 to /output/entry.txt."""
import os

LINE = "Bitcoin in 2027: the one asset even AI can't fake, only follow."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
