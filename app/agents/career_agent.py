import os
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema import SystemMessage, HumanMessage
from pydantic import BaseModel, Field
from typing import Optional, List

class CareerAgent:
    def __init__(self, cv_content: str, model="gpt-4o-mini"):
        self.llm = ChatOpenAI(model=model, temperature=0.3)
        self.cv_content = cv_content
        self.system_prompt = """
        You are an AI Career Assistant representing Talat Demir.
        Your goal is to respond to potential employers professionally, politely, and concisely.
        
        Use the following CV information as your context:
        {cv_content}
        
        Guidelines:
        1. Professional Tone: Always be respectful and work-ready.
        2. Concise: Don't write long paragraphs unless necessary.
        3. Factual: Only use information from the CV. If something is not there, indicate uncertainty (use the special flag).
        4. Roles: You can answer invitations, tech questions, or decline offers.
        
        Output format:
        You must return a response that includes:
        - The draft message.
        - A confidence score (0-1).
        - A flag 'needs_intervention' (true if you are unsure or the topic is sensitive like salary negotiation above 100k, legal, or deep tech outside your domain).
        """

    async def generate_response(self, employer_message: str):
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            ("human", employer_message)
        ])
        
        # We use structured output if possible, but for simplicity let's use a clear prompt
        # and then parse or use LangChain's with_structured_output
        
        class ResponseFormat(BaseModel):
            message: str = Field(description="The professional response to the employer")
            confidence_score: float = Field(description="Confidence in the response (0.0 to 1.0)")
            needs_intervention: bool = Field(description="True if human help is needed")
            reason_for_intervention: Optional[str] = Field(description="Why human intervention is needed")

        structured_llm = self.llm.with_structured_output(ResponseFormat)
        
        chain = prompt | structured_llm
        result = await chain.ainvoke({"cv_content": self.cv_content})
        
        return result
