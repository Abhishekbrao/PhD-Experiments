import json
from collections import OrderedDict

# Paths to the files
jsonl_file_path = 'SummEvalExended/modified_data.jsonl'
text_file_path = 'SummEvalExended/extracted_lines.txt'
output_jsonl_file_path = 'output_file.jsonl'

# Open both files
with open(jsonl_file_path, 'r', encoding='utf-8') as jsonl_file, \
     open(text_file_path, 'r', encoding='utf-8') as text_file, \
     open(output_jsonl_file_path, 'w', encoding='utf-8') as output_file:
    
    # Iterate over both files simultaneously
    for jsonl_line, text_line in zip(jsonl_file, text_file):
        # Parse the JSON line to a dict
        json_obj = json.loads(jsonl_line, object_pairs_hook=OrderedDict)
        
        # Prepare a new OrderedDict, putting 'source' first
        new_json_obj = OrderedDict()
        new_json_obj['source'] = text_line.strip()  # Add the text line as 'source', stripped of the newline character
        
        # Add the rest of the keys from the original object
        for key, value in json_obj.items():
            new_json_obj[key] = value
        
        # Convert the modified OrderedDict back to a JSON string
        modified_json_str = json.dumps(new_json_obj)
        
        # Write the modified JSON string to the output file, followed by a newline
        output_file.write(modified_json_str + '\n')
