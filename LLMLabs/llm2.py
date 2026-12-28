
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
# Outcomes: In the first case, a long general text, while in the second a
# short 2-sentence answer. Facts were invented in both cases: the names of 
# bike rental shops in the first case, and the shop's inventory in the second.


# Exercise 3
print("\n\n--- Exercise 3 ---")
with open(DATA / "brightline" / "rental_prices.txt") as f:
    rental_prices = f.read()
instructions = (
    "Answer the question using only the price list. "
    "If asked 'how much', calculate step by step, then give the total.\n\n"
    "Price list:\n"
    "###\n" + rental_prices + "###\n\n"
    )
question = "How much does an e-bike cost for three days?"
model_prompt = instructions + "Question: " + question + "\n"
print(ask(model_prompt, temperature=0))
print("Compare to calculated price:", 35 * 3 * (1 - 0.15))
# The output depends heavily on the instructions. When instruction was just
# "Aswer the question using only the price list.", the model answered a variant
# of: "The price list does not mention the cost of an e-bike. It only mentions 
# the rental price, which is 35 euro per day." Adding to the instructions the 
# line with "calculate step by step" resulted in a correct calculations and a 
# correct answer, but then the model also prints the steps, and asking it to 
# print only the total doesn't work: the steps are what make the model get the 
# number right, since each step becomes context for the next. If only the 
# total is needed, the steps can be kept but marked, e.g. a final line 
# starting with "TOTAL:", which code can then pick out.


# Exercise 4
print("\n\n--- Exercise 4 ---")
questions = [
    "List the bike types as a bullet list. Output only this list.",
    "Generate a Markdown table with the columns Bike for bike types, and Price"
    " for price per day. Output only the table.",
    "Which is the cheapest bike type? Answer with one word."
    ]
for i, q in enumerate(questions, start=1):
    print("Question", i)
    print(ask(instructions + q), "\n")
# To get the model to answer with only the list I had to add "Output only this 
# list." Without it, the model complained and hedged, and gave much more than 
# just the list. Using `temperature=0` didn't seem to affect the answer But 
# adding that constraint at the end did the trick -- it correctly listed the 
# four bike types.
# For the second question, the model also added something at the end every 
# time, for example "Let me know if you'd like me to help with anything else!". 
# It did so until I added "Output only the table." at the end -- then it output
# the table and nothing but the table. The bike types and prices were correct.
# The third question went well from the start, outputting "Kids" at every run, 
# and no adjustment was needed.


# Exercise 5
print("\n\n--- Exercise 5 ---")
with open(DATA / "brightline" / "customer_messages.txt") as f:
    customer_messages = [m.strip() for m in f.read().split("---")]
print("-- Zero-shot --")
for message in customer_messages:
    classification_0shot = (
        "Classify the message as booking, repair, complaint, damage, or other. Answer with one word for the category.\n"
        "Message: " + message.strip() + "\n"
    )
    print(ask(classification_0shot, temperature=0))
print("---------")
print("-- Few-shot --")
for message in customer_messages:
    classification_fewshot = (
        "Classify the message as booking, repair, complaint, damage, or other. Answer with one word for the category.\n"
        "Message: Can I book two city bikes for Friday?\n"
        "Category: booking\n\n"
        "Message: My gears are slipping, can you fix them?\n"
        "Category: repair\n\n"
        "Message: I booked a city bike yesterday, but when I came in today only cargo bikes were available.\n"
        "Category: complaint\n\n"
        "Message: " + message.strip() + "\n"
        "Category:"
    )
    print(ask(classification_fewshot, temperature=0))
# With these examples, the few-shot variant did extremely poorly. There are 
# too few messages to make a proper set of examples for the model.
