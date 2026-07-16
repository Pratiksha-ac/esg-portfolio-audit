import os

from google import genai


client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_portfolio_advice(compliance_report):

    prompt = f"""
You are an ESG investment compliance advisor.

Analyze this portfolio compliance report:

{compliance_report}

Provide:

1. Overall ESG health
2. Major risks
3. Sustainability improvement suggestions
4. Investment recommendations

Keep the response professional and concise.
"""


    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )


    return response.text