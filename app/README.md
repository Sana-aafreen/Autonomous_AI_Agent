# 🤖 Autonomous AI Document Generation Agent

## Multi-Agent LLM System for Planning, Execution, Reflection & Automated DOCX Generation

---

# 📌 Project Overview

This project implements an autonomous AI agent system that converts natural language business requirements into professionally structured Microsoft Word documents.

Unlike a traditional chatbot that directly generates text, this system follows an agent-based workflow:

User Request
      |
      ↓
Requirement Understanding
      |
      ↓
Planner Agent
      |
      ↓
Task Execution Agent
      |
      ↓
Reviewer Agent (Reflection)
      |
      ↓
DOCX Generator
      |
      ↓
Final Document


The system demonstrates:

- Autonomous planning
- Multi-agent orchestration
- LLM reasoning
- Self-review mechanism
- Document automation
- API development
- Error recovery

# 🎯 Problem Statement

Business users frequently require documents such as:

- Project proposals
- Meeting minutes
- Business reports
- SOP documents
- Technical documents

Creating these manually requires time and repeated effort.

This project automates the complete workflow by allowing an AI agent to:

1. Understand the requirement
2. Create its own execution plan
3. Complete individual tasks
4. Review generated content
5. Produce a final formatted document

# 🏗️ Architecture

Client
 |
 | POST /agent
 |
FastAPI
 |
Orchestrator Agent
 |
 ├── Planner Agent
 |
 ├── Executor Agent
 |
 ├── Reviewer Agent
 |
 └── Document Generator

          |
          ↓

      DOCX Output

      # 🤖 Agent Components

## 1. Orchestrator Agent

File:
agents/orchestrator.py


Role:
Controls complete agent lifecycle.

Responsibilities:

- Accept user request
- Trigger planning
- Execute tasks sequentially
- Send output for review
- Generate final document
- Handle failures


Flow:

Request
 ↓
Plan
 ↓
Execute
 ↓
Review
 ↓
Generate

## 2. Planner Agent

File:
agents/planner.py


The Planner converts an unstructured user request into structured executable tasks.


Example:


Input:

Create a project proposal for AI customer support.


Output:


[
"Create executive summary",
"Define objectives",
"Prepare timeline",
"Add budget assumptions",
"Identify risks",
"Review proposal"
]

## 3. Executor Agent

File:
agents/executor.py


Responsibilities:

- Executes planner tasks
- Uses LLM for content generation
- Maintains execution context
- Sends completed content to reviewer


Supported Documents:

✓ Meeting Minutes
✓ Project Proposal
✓ Business Reports
✓ SOP Documents
✓ Technical Documents

## 4. Reviewer Agent

File:
agents/reviewer.py


Implements Reflection / Self-Check.


Before generating the final DOCX:

Reviewer validates:

✓ Required sections present
✓ Professional formatting
✓ Missing information
✓ Content completeness


If issues are found:

Executor regenerates missing sections.

# 🔥 Implemented Feature: Reflection / Self Check


Most LLM systems follow:

Prompt → LLM → Output


This project improves reliability by implementing:


Generate
   |
   ↓
Review
   |
   ↓
Improve
   |
   ↓
Deliver


Benefits:

- Reduces incomplete documents
- Prevents missing sections
- Improves document quality
- Creates human-like editing behaviour

# 🧩 LLM Architecture


Primary Model:

Gemini Flash


Fallback:

Ollama llama3.2


Failure Handling:


Gemini API Failure

        ↓

Ollama Local Model

        ↓

Continue Execution

# 🧪 Testing

Two integration tests were performed.


## Test 1

Input:

Create meeting minutes for weekly project status meeting.


Result:

SUCCESS


Generated:

Meeting Minutes.docx



## Test 2

Input:

Create a project proposal for launching an AI-powered customer support system.


Result:

SUCCESS


Generated:

AI Customer Support Proposal.docx

# 🐛 Debugging Journey

## Issue 1: Removed Groq Dependency

Problem:

Old imports were referencing deleted Groq service.


Fix:

Updated LLM service architecture.



## Issue 2: Gemini Model Error

Problem:

gemini-2.5-flash unavailable.


Fix:

Migrated to supported Gemini Flash model.



## Issue 3: Ollama Model Error


Problem:

Configured model was not installed.


Fix:

Installed llama3.2 latest and updated configuration.
# 🚀 Running Project


Install dependencies:


pip install -r requirements.txt



Start API:


uvicorn app.main:app --reload



Run Tests:


python test1.py

python test2.py

# 📊 Final Result


Planner Agent       ✅ PASS

Executor Agent      ✅ PASS

Reviewer Agent      ✅ PASS

DOCX Generator      ✅ PASS


Complete Autonomous Workflow Successfully Executed.


Understand → Plan → Execute → Review → Deliver