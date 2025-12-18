from transformers import pipeline # Import the pipeline function from the transformers library which is used to create various NLP models.
#torch :A popular deep learning library used for building and training neural networks.
#transformers :A library that provides pre-trained models and tools for natural language processing tasks. Its developed by Hugging Face.
#pipeline :A high-level API in the transformers library that allows users to easily create and use pre-trained models for various NLP tasks such as text generation, sentiment analysis, translation, etc.

llm=pipeline("text-generation",
            model="google/flan-t5-base",
            max_length=128
            )
# Here, we are creating a text generation pipeline using the "google/flan-t5-base" model with a maximum output length of 128 tokens.
# The resulting pipeline object is stored in the variable llm, which can be used to generate text based on input prompts.


print("AI Agent (type 'exit' to quit)")

while True:
    user_input=input("You: ")
    if user_input.lower()=="exit":
        print("Agent: Bye!")
        break
    prompt=f"Answer the following question: {user_input}"
    response=llm(prompt)
    response_text=response[0]['generated_text']
    
    print(f"Agent: {response_text}")
