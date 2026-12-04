import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Check if a GPU is available, if not, fall back to CPU
device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")


tokenizer = AutoTokenizer.from_pretrained("sshleifer/distilbart-cnn-12-6")
model = AutoModelForSeq2SeqLM.from_pretrained("sshleifer/distilbart-cnn-12-6").to(device)
# Open your input file
with open("/home/shivaniaithal/DistilBart/Query.source", "r") as file:
    text = file.read()

# Open the output file for writing
with open('/home/shivaniaithal/DistilBart/DistilBart-test.txt', 'w') as f:
    # Split the file into multiple articles
    articles = text.split("\n")

    for article in articles:
        # Generate a summary for each article
        inputs = tokenizer.encode("summarize: " + article, return_tensors="pt", max_length=512, truncation=True).to(device)
        summary_ids = model.generate(inputs, max_length=130, min_length=30, length_penalty=2.0, num_beams=4, early_stopping=True)

        # Decode and write the summary to the output file
        summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
        f.write(summary + "\n")
        print(summary)
