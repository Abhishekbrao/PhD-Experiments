from transformers import BertTokenizer, BertForSequenceClassification
import torch

# Load the pre-trained tokenizer and model
tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
model = BertForSequenceClassification.from_pretrained('results/checkpoint-22500')  # Load the model from the 'results' directory

# Make a prediction
def predict(sentence, option1, option2):
    # Concatenate the sentence and each option to form two separate sequences
    sequence1 = sentence.replace('_', option1)
    sequence2 = sentence.replace('_', option2)

    inputs = tokenizer(sequence1, sequence2, truncation=True, padding='max_length', max_length=512, return_tensors='pt')
    outputs = model(**inputs)
    logits = outputs.logits
    probabilities = torch.nn.functional.softmax(logits, dim=-1)
    prediction = torch.argmax(probabilities).item()
    return 'option1' if prediction == 0 else 'option2'

# Use the prediction function
sentence = "She couldn't wear the bra, unlike the shirt, because the _ was not of her size."
option1 = "shirt"
option2 = "bra"
print(predict(sentence, option1, option2))
