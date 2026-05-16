import os
from dotenv import load_dotenv
from nemoguardrails import RailsConfig, LLMRails

# 1. Force load .env file from the project root
# __file__ is in app/guardrails.py, so we go up one level to project root
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(project_root, '.env')
load_dotenv(dotenv_path=env_path)

# 2. Debug: Check if key is loaded
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise EnvironmentError("❌ GOOGLE_API_KEY not found in .env file or environment variables!")

print(f"✅ API Key Loaded: {api_key[:5]}...{api_key[-5:]}")

class GuardrailsEngine:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(GuardrailsEngine, cls).__new__(cls)
            
            # Get the absolute path to the 'config' directory
            config_path = os.path.join(project_root, 'config')
            
            print(f"🔍 Loading NeMo Config from: {config_path}")
            
            if not os.path.exists(config_path):
                raise FileNotFoundError(f"Config directory not found at {config_path}")
            
            try:
                cls._instance.config = RailsConfig.from_path(config_path)
                cls._instance.rails = LLMRails(cls._instance.config)
                print("✅ NeMo Engine Initialized Successfully")
            except Exception as e:
                print(f"❌ Failed to initialize NeMo: {e}")
                raise e
                
        return cls._instance

    def get_rails(self) -> LLMRails:
        return self.rails

# Global instance
try:
    guardrails_engine = GuardrailsEngine().get_rails()
except Exception as e:
    print(f"CRITICAL STARTUP ERROR: {e}")
    exit(1)