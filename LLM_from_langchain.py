    # from langchain_ollama import ChatOllama
    # llm = ChatOllama(model="llama3.2:1b",temperature=1.8,num_predict=15)
    # response = llm.invoke("What is the capital of France?")
    # print(response)
from  langchain_core.prompts  import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException    
from dotenv import load_dotenv
load_dotenv()  # take environment variables from .env.
# from langchain_groq import ChatGroq
# llm = ChatGroq(model="llama-3.1-8b-instant",temperature=1.8,max_tokens=100)
# response = llm.invoke("What is the capital of France?")
# print(response)


# pt = PromptTemplate.from_template("What is the relation between {country1} and {country2}?")
# llm = ChatGroq(model="llama-3.3-70b-versatile")
# #print(llm)
# chain = pt|llm
# response = chain.invoke({"country1": "India" , "country2": "US"})
# print(response.content)

prompt = ''' From below news article , extract revenue and eps in JSON format containing the following keys: 'revenue_actual','revenue_expected','eps_actual','eps_expected' .

Only return the valid JSON . No preamble.

Article
========
{article}
'''
pt = PromptTemplate.from_template(prompt)
llm = ChatGroq(model="llama-3.3-70b-versatile")
print(llm)
chain = pt|llm
article_text = ''' Use the $7B figure for the group of cable networks being spun off as your starting point.

Obtain or estimate the share of cable network revenue that CNBC represents (e.g. # of viewers, ad revenue per hour, brand strength). Say CNBC is ~20-30% of the cable‐networks revenue in that group—it might imply CNBC cable revenue of ~$1.4B-$2.1B (these are rough guesses).

Add digital / subscription revenue: use growth rates mentioned  to estimate subscription revenue. If you can find prior data (e.g. a past revenue for subscriptions), you can grow it by that rate.

Adjust for overlap & costs: only include revenue, not profits; be careful not to double count (ads vs subscriptions vs carriage fees).
Revenue : $1.7B (est) 
'''
res = chain.invoke({"article": article_text})
parser = JsonOutputParser()
data = parser.parse(res.content)
data1 = data['revenue_expected']
print(data1)


