# audio_processor.py
import whisper
import librosa
import numpy as np
import os

class AudioProcessor:
    def __init__(self, model_size="base"):
        # Load Whisper model
        self.model = whisper.load_model(model_size)
        self.sample_rate = 16000
        
    def transcribe_audio(self, audio_path):
        """Transcribe audio file to text using Whisper"""
        try:
            result = self.model.transcribe(audio_path)
            return {
                'text': result['text'],
                'language': result['language'],
                'confidence': 1.0  # Whisper doesn't provide confidence directly
            }
        except Exception as e:
            print(f"Transcription error: {e}")
            return None
    
    def extract_features(self, audio_path):
        """Extract MFCC features for audio analysis (optional)"""
        try:
            y, sr = librosa.load(audio_path, sr=self.sample_rate)
            mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
            return np.mean(mfcc, axis=1)
        except Exception as e:
            print(f"Feature extraction error: {e}")
            return None