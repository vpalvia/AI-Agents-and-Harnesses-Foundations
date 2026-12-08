from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found. Check your .env file.")

def main():

    information = """Elon Reeve Musk (/ˈiːlɒn/ EE-lon; born June 28, 1971) is an industrialist. He is the chief executive officer (CEO) and largest shareholder of Tesla and SpaceX.

    Born into the Musk family in Pretoria, South Africa, Musk emigrated to Canada in 1989. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving to California.

    In 1995, he co-founded Zip2, a web software company. Following its sale in 1999, he co-founded X.com, an e-commerce payment system that merged with Confinity in March 2000 to form PayPal."""

    summary_template = """
    Given the following information about a person:

    {information}

    Create:
    1. A short summary.
    2. Two interesting facts about them.
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )

    llm = ChatOpenAI(
        temperature=1,
        model="gpt-5.6-sol"
    )

    chain = summary_prompt_template | llm

    response = chain.invoke(
        {"information": information}
    )

    print(response.content)


if __name__ == "__main__":
    main()