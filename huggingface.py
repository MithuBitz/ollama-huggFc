
# !pip install transformers

# import os

# # os.environ["HF_TOKEN"] = ""

# model_name="google/gemma-3-1b-it"

# from transformers import AutoTokenizer

# tokenizer = AutoTokenizer.from_pretrained(model_name)

# print(tokenizer("Hello, how are you?"))
# print(tokenizer.get_vocab())

# input_token = tokenizer("Hello, how are you?")["input_ids"]
# print(input_token)

# from transformers import AutoModelForCausalLM

# import torch

# model = AutoModelForCausalLM.from_pretrained(
#     model_name,
#     torch_dtype=torch.float16,
# )

# from transformers import pipeline
# gen_pipeline = pipeline("text-generation", model=model, tokenizer=tokenizer)

# gen_pipeline("Hello, how are you?", max_new_tokens=25)