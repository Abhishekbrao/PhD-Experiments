import json

def process_jsonl(input_filename, output_filename):
    with open(input_filename, 'r') as infile, open(output_filename, 'w') as outfile:
        for line in infile:
            data = json.loads(line)  # Load JSON object from each line of the input file
            
            # Formatting the output as requested
            formatted_text = f"Decoded summary: '{data['decoded']}'\n\nReference summary: '{data['reference']}'"
            
            # Construct the new JSON object with the formatted text
            new_data = {
                "content": formatted_text
            }
            
            # Write the new JSON object to the output file as JSONL (newline-delimited JSON)
            json.dump(new_data, outfile)
            outfile.write('\n')  # Ensure newline separation between JSON objects

# Replace 'input_data.jsonl' and 'output_data.jsonl' with the actual paths to your input and output files
input_filename = r'Dataset/test.jsonl'
output_filename = 'Dataset/test-formatted.jsonl'

# Call the function with the paths to the input and output files
process_jsonl(input_filename, output_filename)
