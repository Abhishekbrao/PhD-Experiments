import json

# Path to the original .jsonl file
input_file_path = 'SummEvalExended/transformed_data.jsonl'

# Path to the new .jsonl file with 'id' and 'reference' fields removed
output_file_path = 'SummEvalExended/modified_data.jsonl'

# Open the input file and read lines
with open(input_file_path, 'r', encoding='utf-8') as input_file:
    # Open the output file where the modified JSON objects will be written
    with open(output_file_path, 'w', encoding='utf-8') as output_file:
        # Iterate over each line in the input file
        for line in input_file:
            # Convert the JSON string to a Python dictionary
            json_obj = json.loads(line)
            
            # Remove 'id' and 'reference' keys from the dictionary
            json_obj.pop('id', None)  # Remove 'id', do nothing if the key is not found
            json_obj.pop('reference', None)  # Remove 'reference', do nothing if the key is not found
            
            # Convert the modified dictionary back to a JSON string
            modified_json_str = json.dumps(json_obj)
            
            # Write the modified JSON string to the output file, followed by a newline character
            output_file.write(modified_json_str + '\n')
