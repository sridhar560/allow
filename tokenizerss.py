from transformers import GPT2Tokenizer

tonkenizer=GPT2Tokenizer.from_pretrained("gpt2")

text="Hello, how are you?"

tokens=tonkenizer.tokenize(text)
print("Original text:",text)
print(tokens)
input_ids=tonkenizer.convert_tokens_to_ids(tokens)
print(input_ids)
decoded_text=tonkenizer.decode(input_ids)
print(decoded_text)