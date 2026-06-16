# intent_classifier.py - Fixed version
import torch
from torch.utils.data import Dataset
import numpy as np
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
import json
import os

# Try to import transformers, provide fallback if not available
try:
    from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    print("Warning: transformers not available. Install with: pip install transformers")

class IntentDataset(Dataset):
    def __init__(self, texts, labels, tokenizer, max_length=128):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length
        
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = self.labels[idx]
        
        encoding = self.tokenizer(
            text,
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }

class IntentClassifier:
    def __init__(self, model_name="distilbert-base-uncased"):
        if not TRANSFORMERS_AVAILABLE:
            raise ImportError("transformers library is required. Run: pip install transformers")
        
        self.model_name = model_name
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = None
        self.intent_labels = ['find_location', 'ask_hours', 'ask_events', 'request_directions']
        self.label_to_id = {label: i for i, label in enumerate(self.intent_labels)}
        self.id_to_label = {i: label for label, i in self.label_to_id.items()}
        
    def create_synthetic_data(self):
        """Create synthetic training data for intent classification"""
        training_data = [
            # find_location intents
            ("Where is the library?", "find_location"),
            ("Can you show me where the cafeteria is?", "find_location"),
            ("I'm looking for the Health Centre", "find_location"),
            ("Where can I find Building NINE?", "find_location"),
            ("What is the location of Adam House?", "find_location"),
            ("Show me the Old Drummond Library", "find_location"),
            ("Where is the Institute for Academic Development?", "find_location"),
            ("Find the Pleasance Theatre for me", "find_location"),
            ("I need to go to the Student Union", "find_location"),
            ("Where is the Health and Wellbeing Centre?", "find_location"),
            ("Tell me where Building NINE is", "find_location"),
            ("Locate the Crew Laboratory", "find_location"),
            
            # ask_hours intents
            ("What time does the library close?", "ask_hours"),
            ("What are the opening hours today?", "ask_hours"),
            ("Is the cafeteria open on Sundays?", "ask_hours"),
            ("When does the Health Centre open?", "ask_hours"),
            ("What time does reception close?", "ask_hours"),
            ("Are you open on weekends?", "ask_hours"),
            ("What are the library hours for today?", "ask_hours"),
            ("When does the gym close?", "ask_hours"),
            ("Tell me the opening times", "ask_hours"),
            ("What time does the Old Drummond Library close?", "ask_hours"),
            ("What are the opening hours of the Health Centre?", "ask_hours"),
            ("Is the Pleasance Theatre open on weekends?", "ask_hours"),
            ("When does The Scholar Hotel reception close?", "ask_hours"),
            
            # ask_events intents
            ("What events are happening this week?", "ask_events"),
            ("Are there any workshops today?", "ask_events"),
            ("What's on at the theatre?", "ask_events"),
            ("Is there a seminar this afternoon?", "ask_events"),
            ("Tell me about upcoming student events", "ask_events"),
            ("Any academic talks this week?", "ask_events"),
            ("What events are in the conference hall?", "ask_events"),
            ("Show me the event schedule", "ask_events"),
            ("Are there any social events?", "ask_events"),
            ("What events are happening at the Pleasance Theatre this week?", "ask_events"),
            ("Are there any workshops scheduled in Adam House today?", "ask_events"),
            ("What student events are taking place?", "ask_events"),
            ("Is there an academic seminar at John Murray Building?", "ask_events"),
            
            # request_directions intents
            ("How do I get from Adam House to the library?", "request_directions"),
            ("Show me the fastest route to Building NINE", "request_directions"),
            ("Can you give me directions to the Health Centre?", "request_directions"),
            ("How can I walk from the IAD to the hotel?", "request_directions"),
            ("Directions from the library to the cafeteria", "request_directions"),
            ("What's the best way to get to the theatre?", "request_directions"),
            ("Route from Building NINE to Crew Lab", "request_directions"),
            ("How to reach the Student Union from Bridge House?", "request_directions"),
            ("Walking directions between buildings", "request_directions"),
            ("How do I get from Adam House to the Old Drummond Library?", "request_directions"),
            ("Show me the fastest route from Building NINE to Crew Laboratory", "request_directions"),
            ("Give me directions to the Health Centre from Bridge House", "request_directions"),
            ("How can I walk from IAD to The Scholar Hotel?", "request_directions"),
        ]
        
        texts = [item[0] for item in training_data]
        labels = [self.label_to_id[item[1]] for item in training_data]
        
        return texts, labels
    
    def train(self, output_dir="./results/intent_model", epochs=15):
        """Train the intent classifier"""
        print("Creating training data...")
        texts, labels = self.create_synthetic_data()
        
        # Split into train/validation
        split = int(0.8 * len(texts))
        train_texts, val_texts = texts[:split], texts[split:]
        train_labels, val_labels = labels[:split], labels[split:]
        
        print(f"Training samples: {len(train_texts)}, Validation samples: {len(val_texts)}")
        
        # Create datasets
        train_dataset = IntentDataset(train_texts, train_labels, self.tokenizer)
        val_dataset = IntentDataset(val_texts, val_labels, self.tokenizer)
        
        # Initialize model
        print("Loading model...")
        self.model = AutoModelForSequenceClassification.from_pretrained(
            self.model_name,
            num_labels=len(self.intent_labels)
        )
        
        # Training arguments
        training_args = TrainingArguments(
            output_dir=output_dir,
            evaluation_strategy="epoch",
            save_strategy="epoch",
            learning_rate=2e-5,
            per_device_train_batch_size=8,
            per_device_eval_batch_size=8,
            num_train_epochs=epochs,
            weight_decay=0.01,
            logging_dir='./results/logs',
            logging_steps=10,
            load_best_model_at_end=True,
            metric_for_best_model="accuracy",
        )
        
        # Trainer
        trainer = Trainer(
            model=self.model,
            args=training_args,
            train_dataset=train_dataset,
            eval_dataset=val_dataset,
            compute_metrics=self.compute_metrics,
        )
        
        # Train
        print("Training started...")
        trainer.train()
        
        # Save model
        os.makedirs("./results/intent_model_final", exist_ok=True)
        self.model.save_pretrained("./results/intent_model_final")
        self.tokenizer.save_pretrained("./results/intent_model_final")
        print(f"Model saved to ./results/intent_model_final")
        
        return trainer
    
    def compute_metrics(self, pred):
        """Compute evaluation metrics"""
        labels = pred.label_ids
        preds = pred.predictions.argmax(-1)
        precision, recall, f1, _ = precision_recall_fscore_support(labels, preds, average='weighted')
        acc = accuracy_score(labels, preds)
        return {
            'accuracy': acc,
            'f1': f1,
            'precision': precision,
            'recall': recall,
        }
    
    def predict(self, text):
        """Predict intent from text"""
        if self.model is None:
            # Try to load trained model
            try:
                self.model = AutoModelForSequenceClassification.from_pretrained("./results/intent_model_final")
                self.tokenizer = AutoTokenizer.from_pretrained("./results/intent_model_final")
            except:
                # Return default intent if model not available
                return {
                    'intent': 'find_location',
                    'confidence': 0.5,
                    'all_scores': {label: 0.25 for label in self.intent_labels}
                }
        
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True, padding=True)
        with torch.no_grad():
            outputs = self.model(**inputs)
            predictions = torch.nn.functional.softmax(outputs.logits, dim=-1)
            pred_id = torch.argmax(predictions, dim=-1).item()
            confidence = predictions[0][pred_id].item()
        
        return {
            'intent': self.id_to_label[pred_id],
            'confidence': confidence,
            'all_scores': {self.id_to_label[i]: float(predictions[0][i]) for i in range(len(self.intent_labels))}
        }