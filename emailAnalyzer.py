import os
import re
from dotenv import load_dotenv
from azure.ai.inference import ChatCompletionsClient
from azure.core.credentials import AzureKeyCredential


def main():
    # Load environment variables from .env in current directory
    load_dotenv()

    api_key = os.getenv("AZURE_INFERENCE_CREDENTIAL")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")

    # Single simple check
    if not all([api_key, endpoint, deployment]):
        raise ValueError("Missing environment variables. Check your .env file.")

    # Create Azure OpenAI client (Resource Endpoint)
    client = ChatCompletionsClient(
        endpoint=f"{endpoint}/openai/deployments/{deployment}",
        credential=AzureKeyCredential(api_key)
    )

    print("\n🚀 AI Customer Support Email Analyzer")
    print("Type 'quit' to exit. Paste the full email and type 'END' on a new line when finished.\n")

    while True:
        print("Paste customer email (type 'END' on a new line when finished):\n")

        lines = []
        while True:
            line = input()
            if line.strip().lower() == "quit":
                print("\nExiting... 👋")
                return
            if line.strip() == "END":
                break
            lines.append(line)

        email = "\n".join(lines).strip()

        if not email:
            print("No email entered — try again.\n")
            continue

        prompt = f"""
You are an enterprise AI assistant.

Analyze the following customer email and return STRICT JSON with:

- category (Billing, Technical, Delivery, General)
- sentiment (Positive, Neutral, Negative)
- order_id (if present, otherwise null)
- summary (1-2 line concise summary)
- suggested_reply (professional and polite tone)

Email:
{email}
"""

        try:
            response = client.complete({
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.3,
                "max_tokens": 800
            })

            result = response.choices[0].message.content

            # Extract the first JSON object from the model output (if any)
            matches = re.findall(r"\{.*?\}", result, re.DOTALL)
            output = matches[0].strip() if matches else result.strip()

            print("\n✅ AI Analysis:\n")
            print(output)
            print("\n" + "-" * 60 + "\n")

        except Exception as e:
            print("\n❌ Error occurred:")
            print(str(e))
            print("\n")


if __name__ == "__main__":
    main()