# Path to the file containing the match information
matches_file_path = 'matched_indices_first_10_tokens.txt'

# Initialize a list to hold all interested indices
interested_indices = []

# Read the matches file and extract all interested indices
with open(matches_file_path, 'r', encoding='utf-8') as matches_file:
    for line in matches_file:
        parts = line.split()
        # Assuming "index X matches line at index Y..." format, with Y being the 9th word (index 8)
        index = int(parts[8])  # Correct position for the index in the split parts
        interested_indices.append(index)

# Path to the new text file with 11k lines
new_file_path = 'SummEvalExended/Query.source'

# Initialize a list to store all extracted lines
extracted_lines = []

# Read the new file once and extract lines corresponding to all interested indices
with open(new_file_path, 'r', encoding='utf-8') as new_file:
    lines = new_file.readlines()  # Read all lines at once

# Extract lines based on interested indices
for index in interested_indices:
    # Check if the index is within the bounds of lines list
    if index < len(lines):
        extracted_lines.append(lines[index])

# Write the extracted lines to a new file
with open('extracted_lines.txt', 'w', encoding='utf-8') as output_file:
    for line in extracted_lines:
        output_file.write(line)
