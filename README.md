# Career Assistant AI Agent 🤖

An intelligent AI agent system designed to communicate with potential employers, evaluate its own responses, and notify the user of important interactions or needed interventions.

## 🏗 Architecture
The system follows a multi-agent architectural pattern with a human-in-the-loop fallback.

```mermaid
graph TD
    A[Employer Message] --> B[Primary Career Agent]
    B --> C{Confidence Check}
    C -- Low Confidence / Sensitive --> D[Unknown Question Tool]
    D --> E[Mobile Notification - Human Needed]
    C -- High Confidence --> F[Critic Agent]
    F --> G{Self-Evaluation}
    G -- Score < 7 --> H[Auto-Revision]
    G -- Score >= 7 --> I[Final Approval]
    H --> I
    I --> J[Mobile Notification - Response Sent]
    I --> K[Terminal/Log Output]
```

### Components
1. **Primary Agent (Career Agent)**: Generates professional responses based on a static CV/Profile context.
2. **Response Evaluator (Critic/Judge)**: Checks the draft for tone, clarity, safety, and hallucinations.
3. **Notification Tool (ntfy.sh)**: Sends real-time push notifications to the user's mobile/desktop.
4. **Unknown Question Detection**: Identifies sensitive topics (salary, legal) or low-confidence answers.

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- OpenAI API Key

### Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up your environment variables in a `.env` file:
   ```env
   OPENAI_API_KEY=your_api_key_here
   ```

### Running the App
Start the FastAPI server:
```bash
python app/main.py
```

### Running Tests
Execute the demonstration test cases:
```bash
python tests/test_cases.py
```

## 🧪 Test Cases
The system is validated against three core scenarios:
1. **Standard Interview Invitation**: Professional acceptance and coordination.
2. **Technical Question**: Matches skills against the CV and identifies expertise.
3. **Unknown/Unsafe Question**: Triggers an alert for sensitive topics (salary, legal) or missing information.

## 📊 Design Decisions
- **Structured Output**: Used Pydantic with LangChain to ensure agents return predictable JSON schemas.
- **ntfy.sh Integration**: Chosen for notifications as it is open-source, requires no registration for basic use, and has a mobile app.
- **Agentic Loop**: The Primary Agent drafts -> Critic evaluates -> Revision happens if necessary.

## 🛠 Tech Stack
- **Backend**: FastAPI
- **LLM Framework**: LangChain + OpenAI GPT-4o-mini
- **Notifications**: ntfy.sh (REST API)
- **Validation**: Pydantic
