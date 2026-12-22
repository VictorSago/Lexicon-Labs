
from pathlib import Path
import ollama


MODEL = "llama3.2"
DATA = Path(__file__).parent


def ask(prompt, system=None, temperature=0.7):
    """Send one prompt to the model and return the answer as text."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    response = ollama.chat(
        model=MODEL,
        messages=messages,
        options={"temperature": temperature}
        )
    return response.message.content


# Exercise 1
print("--- Exercise 1 ---")
general_prompt = "Write about bikes."
specific_prompt = (
    "Write 3 tips for tourists who rent a city bike for the first time. "
    "One sentence each."
    )
print("-- General: --")
print(ask(general_prompt))
print("\n-- Specific: --")
print(ask(specific_prompt))
# Outcomes: In the first case, a long text consisting of several sections with 
# general information about bikes, and in the second case a heading followed 
# by a 3-bullet list, one sentence in each bullet.


# Exercise 2
print("\n\n--- Exercise 2 ---")
question = "Can I rent a bike for my 10-year-old?"
system_msg = (
    "You are a friendly support agent for Brightline Bikes, a bike rental shop. "
    "Answer in at most 2 sentences."
    )
print("-- Without system message: --")
print(ask(question))
print("\n-- With system message: --")
print(ask(question, system=system_msg))
# Outcomes: In the first case, a longish general text, while in the second a
# short 2-sentence answer. Facts were invented in both cases: the names of 
# bike rental shops in the first case, and the shop's inventory in the second.
