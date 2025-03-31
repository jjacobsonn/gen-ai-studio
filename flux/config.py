import os

class Config:
    # Development mode for testing
    DEV_MODE = os.getenv("AI_PAINT_DEV", "true").lower() == "true"
    
    # Model settings
    MODEL_SETTINGS = {
        "dev": {
            "height": 64,
            "width": 64,
            "steps": 3,
            "guidance_scale": 1.0,
            "hidden_size": 16,
            "intermediate_size": 32,
            "num_attention_heads": 1,
            "num_hidden_layers": 1
        },
        "prod": {
            "height": 512,
            "width": 512, 
            "steps": 20,
            "guidance_scale": 3.5,
            "hidden_size": 512,
            "intermediate_size": 1024,
            "num_attention_heads": 8,
            "num_hidden_layers": 8
        }
    }
    
    @classmethod
    def get_settings(cls):
        """Get current environment settings"""
        return cls.MODEL_SETTINGS["dev" if cls.DEV_MODE else "prod"]