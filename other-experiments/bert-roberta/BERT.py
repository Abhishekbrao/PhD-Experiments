import json
import torch
from transformers import BertTokenizer, BertForSequenceClassification, Trainer, TrainingArguments
from torch.utils.data import Dataset

# Define the dataset
class WinogradDataset(Dataset):
    def __init__(self, data):
        self.data = data
        self.tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        row = self.data[idx]
        sentence = row['sentence']
        options = [row['option1'], row['option2']]
        labels = [0 if row['answer'] == "1" else 1]

        inputs = self.tokenizer(sentence, options, truncation=True, padding='max_length', max_length=512)
        inputs['labels'] = torch.tensor(labels)
        return inputs

with open('train_xl.jsonl', 'r') as file:
    data = [json.loads(line) for line in file]

winograd_dataset = WinogradDataset(data)

# Instantiate the model and move it to the GPU
model = BertForSequenceClassification.from_pretrained('bert-base-uncased', num_labels=2)
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model.to(device)

# Define the training arguments
training_args = TrainingArguments(
    output_dir='results/',
    num_train_epochs=10,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=64,
    warmup_steps=500,
    weight_decay=0.01,
    logging_dir='logs/',
)

# Instantiate the Trainer and train on the GPU
trainer = Trainer(
    model=model.to(device),            # Move the model to the GPU
    args=training_args,
    train_dataset=winograd_dataset,
)

# Train the model
trainer.train()
model.save_pretrained('results/')
