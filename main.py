import os

# One line, 125 chars: the goodbye text dies mid-sentence, and Mom is left
# believing a wall charger kidnapped me — the panic, then the twist.
JOKE = "At 1%, I typed 'Mom, I'm fine, don't worry—' and my phone died mid-sentence, so she now believes a wall charger kidnapped me."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
