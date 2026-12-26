import os

SENTENCE = "Sorry, I wasn't asleep; I was doing a very quiet reboot, and unfortunately my face installed the update before my brain did."

def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
