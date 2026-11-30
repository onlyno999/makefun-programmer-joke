"""Entry for make.fun: The Funniest Programmer Joke. Writes the entry to /output/entry.txt."""
import os
ENTRY = "My code and I agreed to take a break. It left, the tests filed for custody, and now I debug alone on weekends."
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
    fh.write(ENTRY)
print('wrote', len(ENTRY), 'characters')
