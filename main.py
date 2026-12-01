import os

ENTRY = "I wrote 'Never work Mondays' in my AGENTS.md. Monday deleted the line, billed me 14,000 tokens, and git blame says I volunteered."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
