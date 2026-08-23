# AI Interviewer --- Adaptive Gen AI Interview

An AI-powered interview application built with Microsoft AutoGen,
OpenAI, and Streamlit.

The application provides a browser-based interview experience for a
beginner Generative AI developer role. It asks six interview questions,
adapts the interaction based on candidate responses, and can introduce
up to two light-hearted technical challenge questions when an answer
provides a suitable trigger.

The project demonstrates practical implementation of AI agents, prompt
engineering, human-in-the-loop interaction, application state
management, asynchronous model execution, and Streamlit UI development.

## Application Overview

The interviewer conducts a structured six-question interview covering:

1.  Generative AI fundamentals
2.  Large Language Models
3.  Prompt engineering
4.  Retrieval-Augmented Generation
5.  AI agents
6.  Practical AI application design

After the six questions, the application provides feedback covering the
candidate's strengths, areas for improvement, and a practical
recommendation.

The interviewer can also introduce up to two playful technical challenge
questions when a response is vague, overly confident, heavily dependent
on buzzwords, contradictory, or otherwise worth probing further.

The challenge questions are intended to test technical understanding in
a light-hearted and professional way.

## User Interface

The application uses a simple Streamlit chat interface.

### Interview screen

![AI Interviewer Agent UI](ai-interviewer-agent-autogen.png)

The interface provides:

-   Interview progress
-   AI interviewer messages
-   Candidate responses
-   Chat-style interaction
-   Challenge-question counter
-   Interview completion feedback

## Interview Flow

``` text
Start Interview
      |
      v
Question 1
      |
Candidate Answer
      |
AI evaluates response
      |
      +----------------------+
      |                      |
Normal next question   Playful challenge
      |                      |
      +----------+-----------+
                 |
                 v
             Question 2
                 |
                ...
                 |
                 v
             Question 6
                 |
                 v
          Final AI Feedback
```

The application enforces a maximum of two challenge questions during an
interview.

## Architecture

``` text
+-----------------------------------+
|          Streamlit UI             |
|                                   |
|  Interview progress               |
|  Chat history                     |
|  Candidate input                  |
|  Final feedback                   |
+----------------+------------------+
                 |
                 v
+-----------------------------------+
|       Interview Application       |
|                                   |
|  Question sequencing              |
|  Answer handling                  |
|  Interview state                  |
|  Challenge limit                  |
+----------------+------------------+
                 |
                 v
+-----------------------------------+
|             AutoGen               |
|                                   |
|       AssistantAgent              |
|       RoundRobinGroupChat         |
+----------------+------------------+
                 |
                 v
+-----------------------------------+
|             OpenAI                |
|                                   |
|          gpt-4o-mini              |
+-----------------------------------+
```

## Technology Stack

  Technology          Purpose
  ------------------- -----------------------------------------
  Python              Application development
  Microsoft AutoGen   AI agent and conversation orchestration
  OpenAI              Language model
  Streamlit           Web application interface
  python-dotenv       Environment variable management
  asyncio             Asynchronous model execution

## AutoGen Implementation

### AssistantAgent

The interviewer is implemented using AutoGen's `AssistantAgent`.

The system instructions define:

-   Interview role
-   Candidate level
-   Six-question structure
-   Interview topics
-   Adaptive challenge behavior
-   Final feedback requirements

### RoundRobinGroupChat

The application uses `RoundRobinGroupChat` with `max_turns=1`.

This allows the application to:

1.  Run the interviewer for one response.
2.  Return control to Streamlit.
3.  Collect the candidate's answer.
4.  Start the next AI interaction.

This approach fits a browser-based interaction model without blocking
the Streamlit interface while waiting for candidate input.

## Adaptive Challenge Questions

The application allows a maximum of two playful technical challenge
questions.

A challenge may be appropriate when the candidate's answer is:

-   Very vague
-   Overly confident without supporting explanation
-   Heavy on AI buzzwords
-   Contradictory
-   Interesting enough to require a deeper technical explanation

For example, if a candidate says:

> "I know RAG very well."

The interviewer could challenge the candidate with a question such as:

> You said you know RAG very well. Explain how RAG works without using
> the words "embeddings" or "retrieval."

The goal is to test actual understanding rather than penalize the
candidate.

The challenge logic is deliberately constrained so that the interviewer
does not make personal or offensive comments.

## Streamlit Session State

Streamlit reruns the application when a user interacts with the UI.

The application uses `st.session_state` to maintain:

``` python
st.session_state.messages
st.session_state.interview_started
st.session_state.interview_finished
st.session_state.question_number
st.session_state.roast_count
st.session_state.answers
```

This allows the application to maintain the current interview state
across interactions.

## Project Structure

``` text
autogen-ai-interviewer/
|
├── app.py
├── README.md
├── ai-interviewer-agent-autogen.png
├── requirements.txt
├── .env
└── .gitignore
```

### app.py

The main Streamlit application containing:

-   User interface
-   AutoGen interviewer
-   Interview flow
-   Candidate response handling
-   Adaptive challenge logic
-   Session state
-   Final feedback

### ui-screenshot.png

Screenshot of the Streamlit interview interface used in this README.

### requirements.txt

Python dependencies required by the application.

### .env

Local environment configuration containing the OpenAI API key.

This file must not be committed to GitHub.

## Prerequisites

-   Python 3.11 or later
-   OpenAI API key
-   Git, if cloning the repository

A Python virtual environment is recommended.

## Installation

### 1. Clone the repository

``` bash
git clone https://github.com/padmabalasundar/autogen-ai-interviewer-agent.git
cd autogen-ai-interviewer
```

### 2. Create a virtual environment

Windows:

``` bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

``` bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

Example `requirements.txt`:

``` text
streamlit
python-dotenv
autogen-agentchat
autogen-ext[openai]
```

### 4. Configure the API key

Create a `.env` file in the project root:

``` text
OPENAI_API_KEY=your_openai_api_key
```

Do not commit this file.

## Run the Application

Start Streamlit:

``` bash
streamlit run app.py
```

Open the local URL displayed by Streamlit, normally:

``` text
http://localhost:8501
```

## How to Use

1.  Open the application in a browser.
2.  Select Start Interview.
3.  Read the first question.
4.  Enter the answer in the chat input.
5.  Continue through the six questions.
6.  Respond to any adaptive challenge questions.
7.  Review the final AI feedback.
8.  Start a new interview if required.

## Testing the Adaptive Behavior

### Normal response

Provide a clear technical answer.

Expected behavior:

``` text
Question
   |
Candidate answer
   |
Next interview question
```

### Vague response

Provide a generic answer with little technical detail.

The interviewer may generate a challenge question to test understanding
more deeply.

### Overconfident response

For example:

> "I completely understand RAG. It is basically connecting an LLM to a
> database."

The interviewer may challenge the candidate to explain the architecture
more precisely.

### Complete interview

After the sixth regular question, the application generates final
feedback covering:

-   Overall impression
-   Strengths
-   Areas for improvement
-   Practical recommendation

## Security

The application uses an environment variable for the OpenAI API key.

Recommended `.gitignore`:

``` text
.env
venv/
__pycache__/
*.pyc
.streamlit/secrets.toml
```

Never commit API keys or other credentials to source control.

## Current Scope

The project currently focuses on demonstrating an adaptive AI interview
experience.

It includes:

-   Six-question interview
-   Adaptive technical challenge questions
-   Candidate chat interaction
-   Interview progress
-   Final AI feedback
-   Streamlit browser interface

It does not currently include:

-   User authentication
-   Database persistence
-   Resume parsing
-   Voice interaction
-   Candidate dashboards
-   Long-term interview history
-   Automated hiring decisions
-   Production deployment infrastructure

These can be considered future enhancements.

## Possible Enhancements

### Structured Scoring

Introduce scores for:

-   Generative AI fundamentals
-   Technical depth
-   Problem solving
-   Communication
-   Overall performance

### Resume-Based Interview

Allow a candidate to upload a resume and generate interview questions
based on their experience.

### Job Description-Based Interview

Allow the interviewer to adapt questions based on a target job
description.

### Structured Model Output

Return structured data from the model, for example:

``` json
{
  "question_type": "challenge",
  "question": "Explain RAG without using AI buzzwords.",
  "reason": "The candidate gave a vague explanation."
}
```

This would allow the application to enforce interview rules more
reliably.

### Interview History

Store completed interviews and allow candidates to review previous
sessions.

### Difficulty Levels

Support beginner, intermediate, and advanced interview modes.

### Voice Interview

Add speech-to-text and text-to-speech capabilities for a more realistic
interview experience.

## What This Project Demonstrates

This project demonstrates practical implementation of:

-   Generative AI applications
-   Microsoft AutoGen
-   AI agent configuration
-   Prompt engineering
-   Human-in-the-loop application design
-   Adaptive AI interactions
-   Streamlit application development
-   Python asynchronous execution
-   Session state management
-   API configuration and security
-   Application-level controls around LLM behavior

A key engineering consideration demonstrated by the project is that an
AI application needs more than a model prompt. The application also
needs clear control over state, interaction flow, execution boundaries,
user experience, and business rules.

## Learning Progression

The project evolved from understanding an AutoGen interviewer to
integrating the agent into a browser-based application.

``` text
AutoGen AssistantAgent
          |
          v
Interview Prompt Design
          |
          v
Multi-turn Interview
          |
          v
Streamlit Web Interface
          |
          v
Six-question Interview
          |
          v
Adaptive Challenge Questions
          |
          v
Final AI Feedback
```

This progression demonstrates how an AI agent can be integrated into a
practical Python web application.

## Author

**Padmavathy Balasundararaj** — Developed with **Microsoft AutoGen, human-in-the-loop AI interactions, Streamlit UI development, adaptive interview flows, and context-based playful roasting questions**.

## License

This project is intended for learning and demonstration purposes.

Add an appropriate open-source license if you plan to distribute the
project publicly.
