import json

def process_data(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
        for line in infile:
            data = json.loads(line)  # Load the line as a JSON object

            # Prepare the content for the "user" role message
            user_content = f"Article: '{data['source']}'\n Summary: '{data['decoded']}'"
            
            # Prepare the scores for the "assistant" role message
            scores = data['scores']
            assistant_content = f"Coherence: {scores['coherence']}, Consistency: {scores['consistency']}, Fluency: {scores['fluency']}, Relevance: {scores['relevance']}."

            # Construct the final JSONL structure for this line
            converted_jsonl = {
                "messages": [
                    {
                        "role": "system",
                        "content": "Imagine you are a human annotator now. You will evaluate the quality of summaries written for a news article. Please follow these steps: \n 1. Carefully read the news article, and be aware of the information it contains. \n 2. Read the proposed summary. \n 3. Rate the summary on four dimensions: coherence, consistency, fluency, and relevance. You should rate on a scale from 1 (worst) to 5 (best). \n Definitions are as follows: \n Coherence: The rating measures the quality of all sentences collectively, to fit together and sound natural. Consider the quality of the summary as a whole. \n Consistency: The rating measures whether the facts in the summary are consistent with the facts in the original article. Consider whether the summary does reproduce all facts accurately and does not make up untrue information. \n Fluency: This rating measures the quality of individual sentences, whether they are well-written and grammatically correct. Consider the quality of individual sentences. \n Relevance: The rating measures how well the summary captures the key points of the article. Consider whether all and only the important aspects are contained in the summary."

                    },
                    {
                        "role": "user",
                        "content": user_content
                    },
                    {
                        "role": "assistant",
                        "content": assistant_content
                    }
                ]
            }

            json.dump(converted_jsonl, outfile)
            outfile.write('\n')  # Write a newline character to separate each entry

# Usage example
input_file = r'output.jsonl'
output_file = r'gpt-format-output.jsonl'
process_data(input_file, output_file)
