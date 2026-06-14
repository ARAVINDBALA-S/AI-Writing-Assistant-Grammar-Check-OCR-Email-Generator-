import os
from openai import OpenAI


class MLBackend:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate_email(
        self,
        userPrompt="Write me a professionally sounding email",
        start="Dear"
    ):
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "user", "content": userPrompt + "\n\n" + start}
                ],
                temperature=0.7,
                max_tokens=150
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"Error: {e}"

    def replace_spaces_with_pluses(self, sample):
        return sample.replace(" ", "+").replace("\n", "+")


# Example
if __name__ == "__main__":
    ml = MLBackend()
    email = ml.generate_email(
        "Write a leave request email for two days due to fever",
        "Dear Sir,"
    )
    print(email)