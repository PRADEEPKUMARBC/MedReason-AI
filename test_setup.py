import sys

def test_imports():
    """Test all critical imports"""
    try:
        print("Testing imports...")
        
        # Core ML
        import torch
        print(f"✓ PyTorch {torch.__version__}")
        
        import transformers
        print(f"✓ Transformers {transformers.__version__}")
        
        import datasets
        print(f"✓ Datasets {datasets.__version__}")
        
        # Data
        import pandas
        print(f"✓ Pandas {pandas.__version__}")
        
        import numpy
        print(f"✓ NumPy {numpy.__version__}")
        
        # RAG
        import faiss
        print(f"✓ FAISS {faiss.__version__}")
        
        from sentence_transformers import SentenceTransformer
        print(f"✓ Sentence Transformers")
        
        # API
        import fastapi
        print(f"✓ FastAPI {fastapi.__version__}")
        
        # Testing
        import pytest
        print(f"✓ Pytest {pytest.__version__}")
        
        print("\n✅ All imports successful!")
        return True
        
    except ImportError as e:
        print(f"\n❌ Import failed: {e}")
        return False

if __name__ == "__main__":
    success = test_imports()
    sys.exit(0 if success else 1)