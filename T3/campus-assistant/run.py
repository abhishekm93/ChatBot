# run.py - Main entry point
import os
import sys
import subprocess

def setup_environment():
    """Setup environment and check dependencies"""
    print("🔧 Checking environment setup...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    
    print("✅ Python version OK")
    
    # Create necessary directories
    os.makedirs("data/audio", exist_ok=True)
    os.makedirs("data/images", exist_ok=True)
    os.makedirs("results/metrics", exist_ok=True)
    os.makedirs("results/figures", exist_ok=True)
    os.makedirs("results/evaluation", exist_ok=True)
    
    print("✅ Directories created")

def train_models():
    """Train intent classifier and prepare models"""
    print("\n🔄 Training intent classifier...")
    
    from intent_classifier import IntentClassifier
    
    classifier = IntentClassifier()
    trainer = classifier.train()
    
    print("✅ Intent classifier trained")
    return classifier

def run_evaluation():
    """Run evaluation suite"""
    print("\n📊 Running evaluation...")
    
    from evaluation import generate_performance_report, create_performance_visualizations
    
    generate_performance_report()
    create_performance_visualizations()
    
    print("✅ Evaluation complete")

def main():
    print("=" * 50)
    print("🏫 Campus Orientation Assistant")
    print("=" * 50)
    
    # Setup
    setup_environment()
    
    # Check if we should train
    if not os.path.exists("results/intent_model_final"):
        train_models()
    else:
        print("✅ Models already trained")
    
    # Run evaluation
    run_evaluation()
    
    # Start web app
    print("\n🚀 Starting web application...")
    subprocess.run(["streamlit", "run", "app.py"])

if __name__ == "__main__":
    main()