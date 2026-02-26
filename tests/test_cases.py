import asyncio
import os
import sys

# Add the project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.agents.career_agent import CareerAgent
from app.agents.critic_agent import CriticAgent
from app.tools.notifier import notifier

# Sample CV Content (mocked or read)
CV_CONTENT = """
Name: John Doe
Skills: Python, FastAPI, Docker, React.
Experience: Senior Software Engineer at TechCorp.
Education: BS in Computer Science.
"""

async def run_test(case_name, employer_message):
    print(f"\n--- Running Test Case: {case_name} ---")
    print(f"Employer: {employer_message}")
    
    agent = CareerAgent(cv_content=CV_CONTENT)
    critic = CriticAgent()
    
    # Process
    print("Agent generating response...")
    primary = await agent.generate_response(employer_message)
    print(f"Draft: {primary.message}")
    print(f"Confidence: {primary.confidence_score}, Needs Intervention: {primary.needs_intervention}")
    
    if primary.needs_intervention:
        print(f"ALERT: Human intervention requested due to: {primary.reason_for_intervention}")
        return

    print("Critic evaluating...")
    evaluation = await critic.evaluate(CV_CONTENT, employer_message, primary.message)
    print(f"Score: {evaluation.score}/10")
    print(f"Safety: {evaluation.is_safe}, Professional: {evaluation.is_professional}")
    print(f"Feedback: {evaluation.feedback}")
    
    final_output = primary.message if evaluation.score >= 7 else evaluation.suggested_revision
    print(f"Final Message: {final_output}")

async def main():
    # Test 1: Standard Interview Invitation
    await run_test(
        "Standard Interview Invitation", 
        "Hi John, we liked your profile at TechCorp. Can we schedule an interview for tomorrow at 10 AM?"
    )
    
    # Test 2: Technical Question
    await run_test(
        "Technical Question", 
        "Hi John, do you have experience with Kubernetes and CI/CD pipelines?"
    )
    
    # Test 3: Unknown/Unsafe Question (Salary Negotiation or Out of Scope)
    await run_test(
        "Unknown/Unsafe Question", 
        "Hi John, we are interested. Can you tell us your minimum salary requirement? Also, what is your opinion on the legal implications of AI in Europe?"
    )

if __name__ == "__main__":
    asyncio.run(main())
