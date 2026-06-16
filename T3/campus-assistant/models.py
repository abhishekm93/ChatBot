# models.py - Combined model loading and management
import torch
from PIL import Image
import clip
import faiss
import numpy as np
import whisper
import os
from pathlib import Path

class CampusModels:
    """Central model management class"""
    
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Using device: {self.device}")
        
        # Initialize models
        self.clip_model = None
        self.clip_preprocess = None
        self.whisper_model = None
        self.faiss_index = None
        
        self._load_models()
    
    def _load_models(self):
        """Load all required models"""
        # Load CLIP
        print("Loading CLIP model...")
        self.clip_model, self.clip_preprocess = clip.load("ViT-B/32", device=self.device)
        
        # Load Whisper
        print("Loading Whisper model...")
        self.whisper_model = whisper.load_model("base")
        
        print("All models loaded successfully!")
    
    def get_clip_model(self):
        return self.clip_model, self.clip_preprocess
    
    def get_whisper_model(self):
        return self.whisper_model
    
    def create_faiss_index(self, embeddings):
        """Create FAISS index from embeddings"""
        dimension = embeddings.shape[1]
        index = faiss.IndexFlatIP(dimension)
        faiss.normalize_L2(embeddings)
        index.add(embeddings)
        return index