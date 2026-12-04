import json
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
from torch.utils.data import Dataset

# Define the dataset
class WinogradDataset(Dataset):
    def __init__(self, data):
        self.data = data
        self.tokenizer = AutoTokenizer.from_pretrained('xlm-roberta-base')

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        row = self.data[idx]
        sentence = row['sentence']
        options = [row['option1'], row['option2']]
        label = 0 if row['answer'] == "1" else 1

    # Tokenize the chosen option along with the sentence
        inputs = self.tokenizer(sentence, options[label], truncation=True, padding='max_length', max_length=512, return_tensors="pt")

    # Remove the batch dimension (since we're only dealing with one example at a time)
        inputs = {key: value.squeeze(0) for key, value in inputs.items()}
        inputs['labels'] = torch.tensor(label)

        return inputs

with open('train_xl.jsonl', 'r') as file:
    data = [json.loads(line) for line in file]

winograd_dataset = WinogradDataset(data)

with open('dev.jsonl', 'r') as file:
    dev_data = [json.loads(line) for line in file]

# Create the validation dataset
winograd_dev_dataset = WinogradDataset(dev_data)


# Instantiate the model and move it to the GPU
model = AutoModelForSequenceClassification.from_pretrained('xlm-roberta-base', num_labels=2)
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model.to(device)

# Define the training arguments
training_args = TrainingArguments(
    output_dir='roberta-results/',
    num_train_epochs=5,
    per_device_train_batch_size=2,
    per_device_eval_batch_size=64,
    warmup_steps=500,
    weight_decay=0.01,
    logging_dir='roberta-logs/',
    save_total_limit=1, # Only keep the best checkpoint# Evaluate after each epoch
    save_strategy='epoch', # Save based on epoch
    evaluation_strategy='epoch', #
    load_best_model_at_end=True,
)

# Instantiate the Trainer and train on the GPU
trainer = Trainer(
    model=model.to(device), # Move the model to the GPU
    args=training_args,
    train_dataset=winograd_dataset,
    eval_dataset=winograd_dev_dataset,
)

# Train the model
trainer.train()
model.save_pretrained('roberta-results/')
