import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.services.llm_service import ask_llm
print(ask_llm("What is 2+2?", "2+2 is 4."))
