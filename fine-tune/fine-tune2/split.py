import json
import random

# File paths
input_file_path = 'gpt-format-output.jsonl'
train_file_path = 'train.jsonl'
test_file_path = 'test.jsonl'
validation_file_path = 'validation.jsonl'

# Split ratios
train_ratio = 0.7
test_ratio = 0.2
# The remainder will be used for validation

# Reading data from the .jsonl file
with open(input_file_path, 'r', encoding='utf-8') as file:
    lines = file.readlines()

# Shuffling the data
random.shuffle(lines)

# Calculating split sizes
total_lines = len(lines)
train_size = int(total_lines * train_ratio)
test_size = int(total_lines * test_ratio)
validation_size = total_lines - train_size - test_size

# Splitting the data
train_data = lines[:train_size]
test_data = lines[train_size:train_size + test_size]
validation_data = lines[train_size + test_size:]

# Writing splits to their respective files
def write_split(data, file_path):
    with open(file_path, 'w', encoding='utf-8') as file:
        for line in data:
            file.write(line)

write_split(train_data, train_file_path)
write_split(test_data, test_file_path)
write_split(validation_data, validation_file_path)

print("Data split into train, test, and validation sets successfully.")
