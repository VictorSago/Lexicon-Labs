
import time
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
print("With temperature 0:")
for i in range(3):
    print(f"Name {i + 1}:", ask(question, temperature=0))
print("With temperature 1.5:")
for i in range(3):
    print(f"Name {i + 1}:", ask(question, temperature=1.5))
# In the first case, the answer is "Pedal & Co." every time
# In the second case, the answers include "Pedal & Co.", "Pedalworks", 
# "Pedalcraft Co.", "Pedal Fusion", "GearHub", "CycleHub".

# Exercise 6
print("--- Exercise 6 ---")
print(1, ask("My name is Alex."))
print(2, ask("What is my name?"))
# `ask()` behaves like a function with no state: its reply can depend only on
# the model's fixed weights, the arguments and random sampling. The second call
# sends a message list containing only "What is my name?", so "Alex" is not
# part of its input. Chat applications seem to remember because they send the
# whole conversation again with every new message.

# Exercise 7
print("--- Exercise 7 ---")
print("Latest Python:", ask("What is the newest version of Python you know about?"))
print("Latest News:", ask("What happened in the news yesterday?"))
# The newest Python the model knows about is Python 3.11 which, according to 
# the model, was released on 2022-12-01. The answer was quite long, listing 
# that version's improvements and other unrelated information.
# About the news, the model informed us that it's "not capable of providing 
# real-time news updates or information about current events." It also 
# informed us that its training data "is based on a snapshot of knowledge up 
# to December 2023", and that it doesn't have "the ability to browse the 
# internet or access current news." It also provided unasked for advice about
# how one can "stay up-to-date on current news".
#
# Given the knowledge cutoff date of December 2023, The news answer makes 
# sense, but the Python answer only partly: 3.11 was released 2022-10-24 -- 
# not 2022-12-01. And 3.12 was released 2023-10-02 -- before the given 
# knowledge cutoff date. The newest events are thinly covered in the training 
# data, and the model generates likely text rather than looking facts up, so 
# it can be out of date and still sound certain, which explains the wrong 
# dates for Python version releases.

# Exercise 8
print("--- Exercise 8 ---")
question = "How many times does the letter r appear in the word strawberry?"
for i in range(10):
    print(i, ask(question))
print("Python's answer:", "strawberry".count("r"))
# The model got "3" only 4 times (3 times as the word "three" and once as the 
# number "3") out of 10 attempts, and "2" the other 6 times (all as the word 
# "twice"), while Python always says 3. The model doesn't see letters: 
# "strawberry" arrives as a few multi-letter tokens, so the positions of the 
# r's are hidden inside them. It also doesn't count, it generates a 
# likely-looking answer, and since sampling is random, the answer varies 
# between runs.

# Exercise 9
# A chatbot writes its answer one small piece at a time. It splits text into
# tokens, which are short chunks of words, and at each step it predicts the
# next token, based on everything written so far. It can do this because of
# training: it was shown enormous amounts of text and adjusted itself until
# it got good at guessing what comes next. The temperature setting decides
# how adventurous the guess is: low means it always picks the most likely
# token, high means it sometimes picks unlikely ones, so answers become more
# varied. Repeating this guess token after token produces the whole answer.

# Exercise 10
print("--- Exercise 10 ---")
throwaway_question = "Hi!"
questions = [
    "Explain what a hash table is in two sentences.",
    "What is the capital of Australia, and why isn't it Sydney?",
    "Give me three tips for learning a new programming language."
    ]
models = ["llama3.2:1b", MODEL]
results = {}

for model in models:
    print(f"=== {model} ===")
    results[model] = {}

    # Warm-up call, so that loading the model isn't included in the timings
    ollama.chat(
        model=model,
        messages=[{"role": "user", "content": throwaway_question}]
        )

    for number, question in enumerate(questions, start=1):
        start = time.perf_counter()
        response = ollama.chat(
            model=model,
            messages=[{"role": "user", "content": question}]
            )
        elapsed = time.perf_counter() - start
        speed = response.eval_count / elapsed

        results[model][number] = {"time": elapsed, "speed": speed}

        print(f"Question {number}:", question)
        print("Answer:", response.message.content)
        print(f"Time: {elapsed:.2f} s")
        print(f"Speed: {speed:.1f} tokens per second")

# Summary table
column_width = 26
header = "Question".ljust(10)
for model in models:
    header += model.center(column_width)
print()
print(header)
print("-" * len(header))
for number in range(1, len(questions) + 1):
    row = str(number).ljust(10)
    for model in models:
        time_taken = results[model][number]["time"]
        speed = results[model][number]["speed"]
        row += f"{time_taken:.2f} s, {speed:.1f} tok/s".center(column_width)
    print(row)

# The simpler model takes less time to answer, and has a higher token/s speed, 
# but its answers are shorter and less exhaustive.
