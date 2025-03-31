from functools import lru_cache
import torch
from .config import Config
from .flux_generation_nf4 import generate_image_with_moons as _generate_raw

class MoonsPipelineWrapper:
    """Production-ready wrapper for Moon's pipeline"""
    
    @staticmethod
    @lru_cache(maxsize=1)
    def get_pipeline():
        """Cached pipeline instance"""
        return _generate_raw

    @classmethod
    def generate(cls, prompt: str, **kwargs):
        """Generate image with fallback mechanisms"""
        try:
            # Use development settings in dev mode
            settings = Config.get_settings()
            
            # Get cached pipeline
            generate_fn = cls.get_pipeline()
            
            # Generate with error handling
            try:
                return generate_fn(prompt)
            except torch.cuda.OutOfMemoryError:
                # Fallback to CPU if CUDA OOM
                print("⚠️ CUDA OOM, falling back to CPU")
                torch.cuda.empty_cache()
                with torch.cpu.device():
                    return generate_fn(prompt)
                    
        except Exception as e:
            print(f"❌ Error in pipeline wrapper: {str(e)}")
            raise