from langchain_groq import ChatGroq

from dotenv import load_dotenv

import os
load_dotenv()

model1=ChatGroq(model='openai/gpt-oss-20b',
                temperature=0,
                api_key= os.getenv("GROQ_API"))
question= input('Enter your question:')
ans=model1.invoke(question)
print(ans.content)