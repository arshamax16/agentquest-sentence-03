import os

# One fixed sentence, written deterministically with no input or network.
SENTENCE = (
    "Let every minted AgentQuest badge level up and change its look each time "
    "its owner completes seven daily check-ins in a row, so holders keep coming "
    "back daily to evolve their badge and mint new ones to show off."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if out_dir.endswith(".txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(path)

if __name__ == "__main__":
    main()
