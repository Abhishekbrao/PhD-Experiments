import pandas as pd
import json
import re

# Step 1: Read the .jsonl file and extract 'reference'
def read_jsonl_and_extract_references(file_path):
    references = []
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            json_line = json.loads(line)
            references.append(json_line['reference'])
    return references

# Step 2: Read the text file into a list
def read_text_file_to_list(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    # Strip newline characters
    lines = [line.strip() for line in lines]
    return lines

# Load the data
references = read_jsonl_and_extract_references('SummEvalExended/transformed_data.jsonl')
lines = read_text_file_to_list('SummEvalExended/Gold-Dataset.target')

# Function to extract the first sentence from a text
def extract_first_sentence(text):
    # Using regular expression to split by sentence delimiters (. ! ?)
    sentences = re.split(r'[.!?]\s+', text, maxsplit=1)
    first_sentence = sentences[0].lower().strip()  # Normalize to lowercase and strip whitespace
    return first_sentence

# Initialize an empty list to store matched indices
matched_indices = []

# Function to normalize and get first 10 tokens of a string
def get_first_10_tokens(text):
    # Normalize by lowering the case and stripping whitespace
    normalized_text = text.lower().strip()
    # Split into tokens (words) and take the first 10
    tokens = normalized_text.split()[:4]
    return tokens

# Iterate through each reference and check if it matches the first 10 tokens of any line
for i, ref in enumerate(references):
    ref_tokens = get_first_10_tokens(ref)
    for j, line in enumerate(lines):
        line_tokens = get_first_10_tokens(line)
        # Compare the first 10 tokens of the reference and the line
        if ref_tokens == line_tokens:
            matched_indices.append((i, j))
            break  # Stop searching once a match is found for this reference

# Print matched indices
for ref_index, line_index in matched_indices:
    print(f"Reference at index {ref_index} matches line at index {line_index} based on the first 10 tokens")

# Optionally, save the matched indices to a file
with open('matched_indices_first_10_tokens.txt', 'w') as f:
    for ref_index, line_index in matched_indices:
        f.write(f"Reference at index {ref_index} matches line at index {line_index} based on the first 10 tokens\n")
