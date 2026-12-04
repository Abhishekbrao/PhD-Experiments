import json

def merge_jsonl_files(article_summary_file, decoded_reference_file, output_file):
    merged_data = []

    with open(article_summary_file, 'r') as file1, open(decoded_reference_file, 'r') as file2:
        articles_summaries = []
        decoded_references = []

        for line in file1:
            line = line.strip()
            if line:
                try:
                    data = json.loads(line)
                    articles_summaries.append(data)
                except json.JSONDecodeError as e:
                    print(f"Error decoding JSON from article summary file: {e}")
                    continue

        for line in file2:
            line = line.strip()
            if line:
                try:
                    data = json.loads(line)
                    decoded_references.append(data)
                except json.JSONDecodeError as e:
                    print(f"Error decoding JSON from decoded reference file: {e}")
                    continue

    if len(articles_summaries) != len(decoded_references):
        print("Warning: The number of entries in the two files does not match.")
        
    for i in range(min(len(articles_summaries), len(decoded_references))):
        article_summary = articles_summaries[i]
        decoded_reference = decoded_references[i]

        merged_entry = {
            "Article": article_summary.get("Article", ""),
            "Summary": article_summary.get("Summary", ""),
            "Reference": decoded_reference.get("reference", "")
        }

        merged_data.append(merged_entry)

    with open(output_file, 'w') as outfile:
        for entry in merged_data:
            json.dump(entry, outfile)
            outfile.write('\n')
article_summary_file =   r"C:\Users\abish\Desktop\Evaluation Metric Final Experiments\extracted_article_summary_output.jsonl"
decoded_reference_file = r"C:\Users\abish\Desktop\Evaluation Metric Final Experiments\processed_summary.json"
output_file = r"C:\Users\abish\Desktop\Evaluation Metric Final Experiments\merged_output.jsonl"
# Merge the files
merge_jsonl_files(article_summary_file, decoded_reference_file, output_file)

print(f"Merged data saved to {output_file}")
