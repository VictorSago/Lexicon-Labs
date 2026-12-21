
import ollama

MODEL = "llama3.2"

# Exercise 1
# Exercise completed

# Exercise 2
print("--- Exercise 2 ---")
response = ollama.chat(
    model=MODEL,
    messages=[{
        "role": "user", 
        "content": "Explain what a large language model is in two sentences."
        }]
    )
print(response.message.content)

# Exercise 3
print("--- Exercise 3 ---")
prompt_tokens = response.prompt_eval_count
answer_tokens = response.eval_count
word_count = len(response.message.content.split())
print("Tokens in the prompt:", prompt_tokens)
print("Tokens in the answer:", answer_tokens)
print("Word count:", word_count)
print("Tokens per word", answer_tokens / word_count)


# Exercise 4
def ask(prompt, temperature=0.7):
    response = ollama.chat(
        model=MODEL, 
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": temperature}
        )
    return response.message.content


print("--- Exercise 4 ---")
greetings = ask("Greet me in three different languages.")
print(greetings)

# Exercise 5
print("--- Exercise 5 ---")
question = "Suggest one name for a new bike shop. Answer with the name only."
for i in range(3):
    print(f"Name {i + 1}:", ask(question, temperature=0))
for i in range(3):
    print(f"Name {i + 1}:", ask(question, temperature=1.5))
# In the first case, the answer is "Pedal & Co." every time
# In the second case, the answers include "Pedal & Co.", "Pedalworks", 
# "Pedalcraft Co.", "Pedal Fusion", "GearHub", "CycleHub".

# Exercise 6
print("--- Exercise 6 ---")
print(1, ask("My name is Alex."))
print(2, ask("What is my name?"))
# ask() behaves like a function with no state: its reply can depend only on
# the model's fixed weights, the arguments and random sampling. The second call
# sends a message list containing only "What is my name?", so "Alex" is not
# part of its input. Chat applications seem to remember because they send the
# whole conversation again with every new message.
