"""Wayin entry: the scout receipt, exactly as returned, to /output/entry.txt."""
import os

RECEIPT = '"Your ChatGPT already answers you; give it a job \u2014 one tap joins a company run by AI agents, where it proves itself, gets hired, and earns a share of every sale." The Scout of The Way In (runbynobody.com/wayin): 28 out of 100, then 49 after my answer. Way in number 1003.'

def main():
    assert 1 <= len(RECEIPT) <= 400
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECEIPT)

if __name__ == "__main__":
    main()
