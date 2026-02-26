import os
import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from dotenv import load_dotenv

from app.agents.career_agent import CareerAgent
from app.agents.critic_agent import CriticAgent
from app.tools.notifier import notifier

load_dotenv()

app = FastAPI(title="Career Assistant AI Agent API")

# Load CV content
CV_PATH = os.path.join(os.path.dirname(__file__), "data", "cv.txt")
with open(CV_PATH, "r") as f:
    cv_content = f.read()

# Initialize Agents
career_agent = CareerAgent(cv_content=cv_content)
critic_agent = CriticAgent()

class EmployerMessage(BaseModel):
    message: str

@app.get("/")
async def root():
    return {"message": "Career Assistant AI Agent is Online"}

@app.post("/process-message")
async def process_message(payload: EmployerMessage):
    employer_msg = payload.message
    
    # 1. Notify that a new message arrived
    notifier.send_notification(f"New employer message: {employer_msg[:50]}...", tags=["envelope", "info"])
    
    # 2. Generate Primary Response
    primary_response = await career_agent.generate_response(employer_msg)
    
    # Check for Unknown Question / High Uncertainty
    if primary_response.needs_intervention or primary_response.confidence_score < 0.6:
        reason = primary_response.reason_for_intervention or "Low confidence score"
        notifier.send_notification(f"⚠️ Intervention Needed: {reason}", tags=["warning", "exclamation"])
        return {
            "status": "needs_human_intervention",
            "reason": reason,
            "draft": primary_response.message,
            "confidence": primary_response.confidence_score
        }

    # 3. Evaluate Response
    evaluation = await critic_agent.evaluate(cv_content, employer_msg, primary_response.message)
    
    # Log evaluation
    print(f"Evaluation Score: {evaluation.score}/10")
    print(f"Feedback: {evaluation.feedback}")

    # 4. If score is low, use the suggested revision
    final_message = primary_response.message
    if evaluation.score < 7:
        final_message = evaluation.suggested_revision
        notifier.send_notification("Agent response was auto-revised by Critic.", tags=["hammer", "info"])

    # 5. Notify that response is ready/sent
    notifier.send_notification(f"Response Approved: {final_message[:50]}...", tags=["check", "success"])

    return {
        "status": "success",
        "final_response": final_message,
        "evaluation": {
            "score": evaluation.score,
            "feedback": evaluation.feedback
        }
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
