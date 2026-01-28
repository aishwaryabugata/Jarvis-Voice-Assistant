from openai import OpenAI
client = OpenAI(
    api_key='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'
)
response = client.responses.create(
    model="gpt-5-nano",
    input="what is coding"
)

print(response.output_text)

