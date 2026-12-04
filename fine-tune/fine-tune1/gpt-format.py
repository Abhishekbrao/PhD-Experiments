import json

def process_data(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
        for line in infile:
            data = json.loads(line)  # Load the line as a JSON object

            # Prepare the content for the "user" role message
            user_content = f"Decoded summary: '{data['decoded']}'\n\nReference summary: '{data['reference']}'"
            
            # Prepare the scores for the "assistant" role message
            scores = data['scores']
            assistant_content = f"Coherence: {scores['coherence']}, Consistency: {scores['consistency']}, Fluency: {scores['fluency']}, Relevance: {scores['relevance']}."

            # Construct the final JSONL structure for this line
            converted_jsonl = {
                "messages": [
                    {
                        "role": "system",
                        "content": "Evaluate the Decoded summary against the Reference summary and rate it on a Likert scale from 1 to 5 (higher better) along the four mentioned dimensions. :\n- Coherence: The collective quality of all sentences. The summary should be well-structured and well-organized, building from sentence to sentence into a coherent body of information.\n- Consistency: The factual alignment between the summary and the source. Only statements entailed by the source document are acceptable. Penalize summaries with hallucinated facts.\n- Fluency: The quality of individual sentences. There should be no formatting problems, capitalization errors, or ungrammatical sentences that impede readability.\n- Relevance: The selection of important content from the source. Include only significant information from the source document and penalize summaries with redundancies or excess information."
                    },
                    {
                        "role": "user",
                        "content": user_content
                    }
                ]
            }

            json.dump(converted_jsonl, outfile)
            outfile.write('\n')  # Write a newline character to separate each entry

# Usage example
input_file = r'Dataset/test.jsonl'
output_file = r'Dataset/test-gpt-format.jsonl'
process_data(input_file, output_file)
