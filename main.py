"""
The desert-island emoji (🏝️) wins as the ultimate symbol of absolute escapism,
instantly evoking pristine seclusion, warm white sand, and total freedom.
"""

import os

def main():
    emoji = "🏝️"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(emoji)

if __name__ == "__main__":
    main()
