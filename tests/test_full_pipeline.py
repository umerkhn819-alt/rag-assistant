import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.core.rag_pipeline import process_document, ask_question

text = """
The Eiffel Tower is a wrought-iron lattice tower on the Champ de Mars in Paris, France.
It is named after the engineer Gustave Eiffel, whose company designed and built the tower.
It was constructed from 1887 to 1889 as the centerpiece of the 1889 World's Fair.
"""

print("Processing document...")
process_document(text)

print("Asking question...")
answer = ask_question("Who is the Eiffel Tower named after?")
print(f"Answer: {answer}")
