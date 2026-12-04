import json

def extract_relevant_fields(input_filename, output_filename):
    with open(input_filename, 'r') as infile, open(output_filename, 'w') as outfile:
        for line in infile:
            data = json.loads(line)
            relevant_data = {
                "decoded": data.get("decoded", ""),
                "reference": data.get("reference", "")
            }
            json.dump(relevant_data, outfile)
            outfile.write('\n')

# File paths
input_filename = r"C:\Users\abish\Desktop\Evaluation Metric Final Experiments\system+reference+scores.jsonl"
output_filename = r"C:\Users\abish\Desktop\Evaluation Metric Final Experiments\processed_summary.json"

# Extract relevant fields and save to new file
extract_relevant_fields(input_filename, output_filename)

print(f"Processed data saved to {output_filename}")
