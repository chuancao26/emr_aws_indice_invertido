#!/usr/bin/env python3
import sys

def main():
    current_word = None
    current_docs = set()

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
            
        try:
            word, doc_id = line.split('\t', 1)
        except ValueError:
            continue

        if current_word == word:
            current_docs.add(doc_id)
        else:
            if current_word:
                docs_str = ", ".join(sorted(list(current_docs)))
                print(f"{current_word}\t[{docs_str}]")
            
            current_word = word
            current_docs = {doc_id}

    if current_word:
        docs_str = ", ".join(sorted(list(current_docs)))
        print(f"{current_word}\t[{docs_str}]")

if __name__ == "__main__":
    main()
