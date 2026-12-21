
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
