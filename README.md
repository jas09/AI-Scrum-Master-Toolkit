# AI Scrum Master Toolkit

## 📺 Project Walkthrough

## Phase 1 - AI Retrospective Coach
https://github.com/user-attachments/assets/acc7cad3-48e6-49b5-96bc-9c7e6630ef34

An AI-powered Scrum Master portfolio project that uses a locally hosted Large Language Model (LLM) to support sprint retrospective analysis, identify recurring team impediments, track improvement actions, and evaluate whether those actions produce measurable outcomes.

The goal is to demonstrate how a Scrum Master can use AI responsibly to turn retrospective feedback into evidence-based, trackable improvement.

## Project Overview

Retrospectives often produce useful observations, but teams can struggle to convert them into specific actions and verify whether those actions improve future sprints.

The AI Scrum Master Toolkit addresses this challenge by combining:

- Local LLM-powered retrospective analysis
- Cross-sprint recurring-pattern detection
- Persistent retrospective and improvement-action storage
- Action ownership, target sprint, status, and outcome tracking
- Deterministic validation of improvement recommendations

The application is designed as a practical demonstration of AI-assisted Scrum Master work. AI-generated analysis should be reviewed by the Scrum Master and the team; it does not replace team discussion or decision-making.

## Implemented Features

### 1. AI Retrospective Coach
- Analyzes sprint retrospective feedback.
- Organizes observations into useful themes and improvement areas.
- Generates recommendations to support the Scrum Master's follow-up.

### 2. Cross-Sprint Pattern Detection
- Examines retrospective records across multiple sprints.
- Identifies issues that recur over time.
- Helps distinguish recurring problems from one-off observations.

### 3. Historical Retrospective Analysis
- Uses stored retrospective history to provide a broader view of team improvement themes.
- Helps the Scrum Master review patterns across sprints.

### 4. Improvement Action Tracking
- Records an improvement action, owner, originating sprint, target sprint, and success metric.
- Supports tracking action status and recording outcome notes.
- Persists action records so they remain available after application restarts.

### 5. Recommendation Quality Validation
- Checks that an improvement recommendation includes an action, an owner, and a success metric.
- Checks for a measurable numeric target in the success metric.
- Rejects incomplete or vague recommendations before they are saved.

## Technology Stack

| Area | Technology |
|---|---|
| Programming language | Python |
| User interface | Streamlit |
| Local LLM runtime | Ollama |
| LLM | Qwen 3.5 9B (configured locally) |
| Database | SQLite |
| Automated testing | pytest |

## Architecture

```text
                         Streamlit UI
                            app.py
                              |
             +----------------+----------------+
             |                |                |
       Retrospective      Improvement       Historical /
          Coach          Action Tracking    Pattern Views
             |                |                |
             +----------------+----------------+
                              |
                     Service Layer
          +-------------------+-------------------+
          |                   |                   |
    LLM Service         Pattern Service     Database Service
          |                   |                   |
       Ollama             Cross-sprint          SQLite
       (local)              analysis          persistence
                              |
                 Recommendation Validator
                              |
                    Automated Test Suite
                           (pytest)
```

## Project Structure

```text
AI_Scrum_Master_Toolkit/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── modules/
│   └── retrospective_coach.py
│
├── prompts/
│   ├── retrospective_prompt.txt
│   ├── historical_analysis_prompt.txt
│   └── action_effectiveness_prompt.txt
│
├── services/
│   ├── llm_service.py
│   ├── database_service.py
│   ├── pattern_service.py
│   ├── action_effectiveness_service.py
│   └── recommendation_validator.py
│
├── data/
│   └── sample_sprints.json
│
├── database/
│   └── app.db                 # Created locally; excluded from Git
│
└── tests/
    ├── test_ai_recommendation_quality.py
    ├── test_ai_response_quality.py
    ├── test_pattern_service.py
    └── test_retrospective_coach.py
```

The local database, virtual environment, environment variables, and personal generated reference outputs are excluded from version control through `.gitignore`.

## Prerequisites

- Python 3.12 (the project was developed and tested with Python 3.12.4)
- Git
- Ollama installed and running locally
- The configured Ollama model available locally

For the current local setup, the model is `qwen3.5:9b`.

## Installation and Setup

### 1. Clone the repository

```powershell
git clone https://github.com/jas09/AI-Scrum-Master-Toolkit.git
cd AI-Scrum-Master-Toolkit
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Start Ollama

Make sure Ollama is installed and running. Download the configured model if it is not already available:

```powershell
ollama pull qwen3.5:9b
```

The current LLM service configuration uses the local Ollama API. Check `services/llm_service.py` if your Ollama endpoint or model name differs from the project's local configuration.

### 5. Run the application

```powershell
streamlit run app.py
```

Streamlit will display the local address for the application in the terminal, usually `http://localhost:8501`.

## Running Tests

Run the complete automated test suite from the project root:

```powershell
pytest -v
```

The project has passed **12 automated tests** in the current development baseline. These cover retrospective response quality, recommendation validation, recurring-pattern detection, and retrospective coach behavior.

Test results may vary if the code or dependencies change.

## Example Measurable Improvement Action

**Improvement area:** Pull requests are taking too long to receive their first code review.

**Recommended action:** The team agrees to review new pull requests within one working day and raise a blocker when that target is at risk.

**Owner:** Development Team

**Success metric:** At least 90% of pull requests receive their first review within 24 working hours.

**Review:** Check the metric in the following sprint and record the outcome during the retrospective.

This example illustrates the difference between a vague action such as “Improve code reviews” and an action with an observable success measure.

## Responsible Use of AI

- AI-generated root causes and recommendations must be checked against the evidence provided by the team.
- The Scrum Master and team remain accountable for interpreting feedback and agreeing on actions.
- Avoid entering confidential company, customer, employee, or production information into prompts unless the environment and data handling have been approved.
- A locally hosted model can reduce reliance on external LLM APIs, but local hosting alone does not guarantee data security.

## Current Scope and Future Enhancements

The current implemented focus is retrospective analysis and continuous-improvement tracking.

Potential future enhancements include:

- AI stakeholder report generation
- AI Daily Scrum and impediment briefing
- Product backlog readiness analysis
- Jira integration for retrieving sprint and backlog information
- More comprehensive evaluation of LLM output quality and groundedness

These are roadmap ideas and should not be considered implemented unless they are added and tested in the repository.

## Portfolio Objective

This project demonstrates practical application of AI in Scrum Master responsibilities, including:

- Facilitating evidence-based retrospectives
- Identifying recurring impediments across sprints
- Converting improvement opportunities into owned actions
- Defining measurable success criteria
- Following up on outcomes and continuous improvement
- Testing AI-assisted workflows with automated quality checks

## Author

Azharulla Mohammed

Senior QA Engineer | AI Evaluation Engineer

14+ years in Software Quality Engineering and AI Testing

**GitHub:** [@jas09](https://github.com/jas09)

**Repository:** [AI Scrum Master Toolkit](https://github.com/jas09/AI-Scrum-Master-Toolkit)
