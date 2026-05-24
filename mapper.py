#!/usr/bin/env python3
import sys
import os
import re

def main():
    input_file = os.environ.get('mapreduce_map_input_file', os.environ.get('map_input_file', 'unknown_file'))
    doc_id = os.path.basename(input_file)

    for line in sys.stdin:
        line = line.strip().lower()
        words = re.findall(r'\b\w+\b', line)
        
        for word in words:
            print(f"{word}\t{doc_id}")

if __name__ == "__main__":
    main()
