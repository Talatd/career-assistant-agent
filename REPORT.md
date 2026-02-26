# Career Assistant AI Agent - Project Report

## 1. Introduction
The Career Assistant AI Agent is designed to act as an intermediary between a job seeker and potential employers. It automates initial communications while ensuring a high standard of professionalism and accuracy through a self-correction loop and human-in-the-loop triggers.

## 2. Architecture Design
The system architecture consists of four main layers:

### 2.1. Perception Layer
The system receives unstructured text (employer messages) via a FastAPI endpoint.

### 2.2. Reasoning Layer (Dual-Agent System)
- **Primary Career Agent**: This agent is responsible for the creative task of drafting a response. It uses the user's CV as a "ground truth" document.
- **Critic Agent**: Acting as a "hallucination filter," this agent reviews the primary agent's output. It compares the draft against the CV to ensure no false claims are made and checks for professional etiquette.

### 2.3. Tooling Layer
- **Mobile Notification Tool**: Integrated with `ntfy.sh`. This ensures the user is aware of every interaction without having to check logs.
- **Intervention Tool**: A logic branch that detects high-risk questions (e.g., salary, legal, or deep technical voids) and pauses automation to request human input.

### 2.4. Orchestration Layer
The FastAPI backend manages the flow between these components, handling state and responses.

## 3. Evaluation Strategy
The agents use **LLM-as-a-Judge** with structured Pydantic outputs. 
- **Scoring**: The Critic agent assigns a score from 0 to 10.
- **Thresholds**: Any score below 7 triggers an automatic revision using the Critic's feedback.
- **Safety**: A boolean `is_safe` flag is used to detect hallucinations immediately.

## 4. Failure Cases & Mitigation
- **Hallucinations**: Mitigated by the Critic Agent and the `is_safe` check.
- **Ambiguity**: Mitigated by the `confidence_score`. If the LLM is less than 60% sure, it defaults to human intervention.
- **API Downtime**: The system is designed with standard error handling to notify the user if the "brain" (LLM) is unavailable.

## 5. Reflection
This project demonstrates the power of multi-agent systems in reducing the risks associated with LLM autonomy. By separating the "creator" from the "evaluator," we achieve a significantly higher level of reliability than a single-prompt system. Future improvements could include RAG (Retrieval-Augmented Generation) for larger document sets and a memory module to track multi-turn conversations.

## 6. Demonstration Output (Mock)
- **Input**: "What is your expected salary?"
- **Agent Action**: Detects "Salary" -> Flags `needs_intervention: true`.
- **Notification**: "⚠️ Alert: Salary negotiation detected. Human input required."
