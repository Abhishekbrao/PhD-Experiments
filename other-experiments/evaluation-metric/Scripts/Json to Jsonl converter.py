import json

def convert_json_to_jsonl(input_json_file, output_jsonl_file):
    with open(input_json_file, 'r') as infile, open(output_jsonl_file, 'w') as outfile:
        data = json.load(infile)
        for entry in data:
            json.dump(entry, outfile)
            outfile.write('\n')

# Define file paths
input_json_file = r"C:\Users\abish\Desktop\Evaluation Metric Final Experiments\extracted_article_summary.json"
output_jsonl_file = r"C:\Users\abish\Desktop\Evaluation Metric Final Experiments\extracted_article_summary_output.jsonl"

# Convert JSON to JSONL
convert_json_to_jsonl(input_json_file, output_jsonl_file)

print(f"Converted {input_json_file} to {output_jsonl_file}")
