# image_processor.py
import torch
import clip
from PIL import Image
import faiss
import numpy as np
import os
from pathlib import Path

class ImageProcessor:
    def __init__(self, knowledge_base):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model, self.preprocess = clip.load("ViT-B/32", device=self.device)
        self.knowledge_base = knowledge_base
        self.index = None
        self.building_texts = []
        self._build_faiss_index()
        
    def _build_faiss_index(self):
        """Build FAISS index from building descriptions"""
        self.building_texts = []
        text_embeddings = []
        
        for building_name, info in self.knowledge_base.items():
            # Create rich text description for each building
            description = f"{building_name}. {info['description']}. Category: {info['category']}. {info['opening_hours']}"
            self.building_texts.append(building_name)
            
            # Tokenize and encode text
            text_tokens = clip.tokenize([description]).to(self.device)
            with torch.no_grad():
                embedding = self.model.encode_text(text_tokens)
                embedding = embedding.cpu().numpy()
                text_embeddings.append(embedding)
        
        # Stack embeddings and build FAISS index
        text_embeddings = np.vstack(text_embeddings)
        self.index = faiss.IndexFlatIP(text_embeddings.shape[1])  # Inner product for cosine similarity
        faiss.normalize_L2(text_embeddings)
        self.index.add(text_embeddings)
        
    def process_image(self, image_path):
        """Process uploaded image and find matching building"""
        try:
            # Load and preprocess image
            image = Image.open(image_path).convert('RGB')
            image_input = self.preprocess(image).unsqueeze(0).to(self.device)
            
            # Encode image
            with torch.no_grad():
                image_features = self.model.encode_image(image_input)
                image_features = image_features.cpu().numpy()
                faiss.normalize_L2(image_features)
            
            # Search FAISS index
            distances, indices = self.index.search(image_features, k=3)
            
            # Return top matches with confidence scores
            matches = []
            for idx, distance in zip(indices[0], distances[0]):
                matches.append({
                    'building': self.building_texts[idx],
                    'confidence': float(distance)
                })
            
            return matches
            
        except Exception as e:
            print(f"Error processing image: {e}")
            return None
    
    def get_building_by_name(self, building_name):
        """Get building info by exact name match"""
        for name, info in self.knowledge_base.items():
            if name.lower() == building_name.lower():
                return name, info
        return None, None