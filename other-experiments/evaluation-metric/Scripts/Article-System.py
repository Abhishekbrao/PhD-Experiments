import json

def extract_article_and_summary(input_json):
    extracted_data = []
    
    for json_object in input_json.strip().splitlines():
        if json_object.strip():
            try:
                data = json.loads(json_object)
                article_content = None
                summary_content = None
                for message in data['messages']:
                    if message['role'] == 'user' and 'Article:' in message['content']:
                        article_start = message['content'].find("Article: '") + len("Article: '")
                        article_end = message['content'].find("'\n Summary:")
                        if article_end == -1:
                            article_end = message['content'].find("'", article_start)
                        article_content = message['content'][article_start:article_end].strip()
                    if message['role'] == 'user' and 'Summary:' in message['content']:
                        summary_start = message['content'].find("Summary: '") + len("Summary: '")
                        summary_end = message['content'].rfind("'")
                        summary_content = message['content'][summary_start:summary_end].strip()
                if article_content and summary_content:
                    extracted_data.append({'Article': article_content, 'Summary': summary_content})
            except json.JSONDecodeError as e:
                print(f"Error decoding JSON object: {json_object} - {e}")
    
    return extracted_data


# Read the input from summary.json
with open(r"C:\Users\abish\Desktop\Evaluation Metric Final Experiments\article+system+scores.jsonl", 'r') as file:
    input_json = file.read()

# Extract the Article and Summary
extracted_data = extract_article_and_summary(input_json)

# Convert the extracted data back to JSON string for output
output_json = json.dumps(extracted_data, indent=4)

# Write the output to a new file
with open(r"C:\Users\abish\Desktop\Evaluation Metric Final Experiments\extracted_article_summary.json", 'w') as file:
    file.write(output_json)

print("Extracted data has been written to extracted_summary.json")
