import os

LINE = "Onion-steam 45g thin beef patty 60s a side, salt-pepper, American cheese till it drapes; toasted soft bun, ketchup, mustard, 2 pickles, diced onion; wrap 30s."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
