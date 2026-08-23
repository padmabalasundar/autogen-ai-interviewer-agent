import asyncio

import streamlit as st
from dotenv import load_dotenv

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient


# ============================================================
# Configuration
# ============================================================

load_dotenv()

st.set_page_config(
    page_title="AI Interviewer",
    page_icon="🎯",
    layout="centered",
)


# ============================================================
# Interview Configuration
# ============================================================

TOTAL_QUESTIONS = 6
MAX_ROASTS = 2


# ============================================================
# Create Interviewer
# ============================================================

def create_interviewer():

    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini"
    )

    interviewer = AssistantAgent(
        name="interviewer",
        model_client=model_client,
        system_message=(
            "You are a friendly and professional interviewer "
            "for a beginner Gen AI developer role.\n\n"

            "The interview has exactly 6 regular questions.\n\n"

            "Your job is to evaluate the candidate's answers "
            "and continue the interview naturally.\n\n"

            "Ask ONE question at a time.\n\n"

            "The regular interview should cover:\n"
            "1. Generative AI fundamentals\n"
            "2. LLMs\n"
            "3. Prompt engineering\n"
            "4. RAG\n"
            "5. AI agents\n"
            "6. Practical AI application design\n\n"

            "ADAPTIVE ROASTING:\n\n"

            "Sometimes the candidate may give an answer that "
            "is vague, overly confident, uses many buzzwords "
            "without explanation, or makes an interesting claim "
            "that deserves a playful challenge.\n\n"

            "When this happens, you may ask a playful "
            "ROASTING QUESTION.\n\n"

            "A roasting question must be:\n"
            "- Light-hearted\n"
            "- Professional\n"
            "- Relevant to the candidate's answer\n"
            "- Intended to challenge the candidate, not insult them\n"
            "- Free from personal, sensitive, or offensive remarks\n\n"

            "There can be a maximum of 2 roasting questions "
            "during the entire interview.\n\n"

            "Do not use a roasting question simply for the sake "
            "of using one. Only use it when the candidate's "
            "answer provides a reasonable trigger.\n\n"

            "After all 6 regular questions have been answered, "
            "provide final feedback.\n\n"

            "Final feedback should include:\n"
            "- Overall impression\n"
            "- Strengths\n"
            "- Areas for improvement\n"
            "- One practical recommendation\n\n"

            "Keep the interview friendly and encouraging."
        ),
    )

    return interviewer, model_client


# ============================================================
# Run One AutoGen Interaction
# ============================================================

async def run_interviewer(prompt):

    interviewer, model_client = create_interviewer()

    team = RoundRobinGroupChat(
        [interviewer],
        max_turns=1,
    )

    try:

        result = await team.run(
            task=prompt
        )

        for message in reversed(result.messages):

            if (
                hasattr(message, "source")
                and message.source == "interviewer"
            ):

                return message.content

        return None

    finally:

        await model_client.close()


# ============================================================
# Synchronous Wrapper
# ============================================================

def get_ai_response(prompt):

    return asyncio.run(
        run_interviewer(prompt)
    )


# ============================================================
# Session State
# ============================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


if "interview_started" not in st.session_state:

    st.session_state.interview_started = False


if "interview_finished" not in st.session_state:

    st.session_state.interview_finished = False


if "question_number" not in st.session_state:

    st.session_state.question_number = 0


if "roast_count" not in st.session_state:

    st.session_state.roast_count = 0


if "answers" not in st.session_state:

    st.session_state.answers = []


# ============================================================
# Header
# ============================================================

st.title("🎯 AI Interviewer")

st.caption(
    "Adaptive Gen AI Developer Interview"
)

st.divider()


# ============================================================
# Sidebar
# ============================================================

with st.sidebar:

    st.header("Interview")

    if not st.session_state.interview_started:

        st.info("Ready to begin")

    elif st.session_state.interview_finished:

        st.success("Interview completed")

    else:

        st.info(
            f"Question "
            f"{st.session_state.question_number} "
            f"/ {TOTAL_QUESTIONS}"
        )

    st.divider()

    st.subheader("Interview Format")

    st.markdown(
        """
        **6 regular questions**

        Questions cover:

        - Gen AI fundamentals
        - LLMs
        - Prompt engineering
        - RAG
        - AI agents
        - Practical AI design
        """
    )

    st.divider()

    st.subheader("Adaptive Challenge")

    st.write(
        "The interviewer may introduce up to "
        "**2 playful challenge questions** "
        "based on your answers."
    )

    st.divider()

    if st.session_state.interview_started:

        st.metric(
            "Roasting Questions",
            f"{st.session_state.roast_count} / {MAX_ROASTS}",
        )


# ============================================================
# Welcome Screen
# ============================================================

if not st.session_state.interview_started:

    st.subheader("Welcome!")

    st.write(
        "This is a **6-question adaptive interview** "
        "for a beginner Generative AI developer role."
    )

    st.write(
        "The interviewer will evaluate your answers "
        "and may challenge you with up to two playful "
        "follow-up questions."
    )

    st.info(
        "💡 Tip: Explain your answers in your own words. "
        "You don't need to use complicated terminology."
    )

    st.write("")

    if st.button(
        "🚀 Start Interview",
        type="primary",
        use_container_width=True,
    ):

        st.session_state.interview_started = True

        st.session_state.question_number = 1

        st.session_state.roast_count = 0

        first_question = get_ai_response(
            """
            Start the interview.

            Ask Question 1 of 6.

            The first question should test the candidate's
            basic understanding of Generative AI.

            Ask ONE short question only.

            Do not provide feedback yet.
            """
        )

        if first_question:

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": first_question,
                }
            )

        st.rerun()


# ============================================================
# Interview Progress
# ============================================================

if st.session_state.interview_started:

    if not st.session_state.interview_finished:

        current_question = min(
            st.session_state.question_number,
            TOTAL_QUESTIONS,
        )

        st.write(
            f"**Interview Progress — "
            f"Question {current_question} "
            f"of {TOTAL_QUESTIONS}**"
        )

        st.progress(
            current_question / TOTAL_QUESTIONS
        )

        st.divider()


# ============================================================
# Display Conversation
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


# ============================================================
# Candidate Input
# ============================================================

if (
    st.session_state.interview_started
    and not st.session_state.interview_finished
):

    answer = st.chat_input(
        "Type your answer..."
    )

    if answer:

        # ----------------------------------------------------
        # Save candidate answer
        # ----------------------------------------------------

        st.session_state.messages.append(
            {
                "role": "user",
                "content": answer,
            }
        )

        st.session_state.answers.append(
            answer
        )

        current_question = (
            st.session_state.question_number
        )

        # ----------------------------------------------------
        # Questions 1 - 5
        # ----------------------------------------------------

        if current_question < TOTAL_QUESTIONS:

            next_question = (
                current_question + 1
            )

            previous_answers = "\n\n".join(
                [
                    f"Question {i + 1}: {ans}"
                    for i, ans in enumerate(
                        st.session_state.answers
                    )
                ]
            )

            roast_instruction = ""

            if (
                st.session_state.roast_count
                < MAX_ROASTS
            ):

                roast_instruction = """
You may introduce a playful roasting question if
the candidate's latest answer genuinely warrants it.

A roasting question could be appropriate if the answer is:
- Very vague
- Extremely confident without explanation
- Heavy on AI buzzwords
- Contradictory
- Interesting enough to deserve a playful challenge

If you use a roasting question:

1. Keep it professional.
2. Do not insult the candidate.
3. Do not make personal comments.
4. Keep it related to the candidate's answer.
5. Make it clear that it is a playful challenge.

Do not use more than one roasting question at this point.
"""

            prompt = f"""
You are conducting a beginner Gen AI developer interview.

The candidate has just answered Question
{current_question}.

Candidate's latest answer:

{answer}

Previous interview answers:

{previous_answers}

There are {TOTAL_QUESTIONS} regular questions in total.

The next regular question is Question {next_question}.

{roast_instruction}

If you decide to ask a roasting question, ask the
roasting question first.

Otherwise, ask Question {next_question}.

Ask ONE question only.

Do not provide final feedback yet.
"""

            response = get_ai_response(
                prompt
            )

            if response:

                # --------------------------------------------
                # Detect whether AI generated a roast
                # --------------------------------------------

                lower_response = response.lower()

                roast_keywords = [
                    "roast",
                    "roasting",
                    "playful challenge",
                ]

                is_roast = any(
                    keyword in lower_response
                    for keyword in roast_keywords
                )

                if (
                    is_roast
                    and st.session_state.roast_count
                    < MAX_ROASTS
                ):

                    st.session_state.roast_count += 1

                    response = (
                        "🔥 **Playful Challenge**\n\n"
                        + response
                    )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response,
                    }
                )

            st.session_state.question_number = (
                next_question
            )

        # ----------------------------------------------------
        # Question 6 - Final Feedback
        # ----------------------------------------------------

        else:

            all_answers = "\n\n".join(
                [
                    f"Question {i + 1}: {ans}"
                    for i, ans in enumerate(
                        st.session_state.answers
                    )
                ]
            )

            final_prompt = f"""
You are completing a beginner Gen AI developer interview.

The candidate has now answered all 6 regular questions.

Candidate answers:

{all_answers}

Provide final interview feedback.

Include:

### Overall Impression

Give a short assessment.

### Strengths

Mention 2 or 3 specific strengths based on the
candidate's answers.

### Areas for Improvement

Mention 2 or 3 specific areas that could be improved.

### Recommendation

Give one practical recommendation for the candidate's
next step in learning or interview preparation.

Keep the feedback encouraging and constructive.

Do not ask another question.
"""

            response = get_ai_response(
                final_prompt
            )

            if response:

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response,
                    }
                )

            st.session_state.interview_finished = True

        st.rerun()


# ============================================================
# Interview Complete
# ============================================================

if st.session_state.interview_finished:

    st.divider()

    st.success(
        "🎉 Interview completed!"
    )

    st.write(
        "You completed all 6 interview questions."
    )

    if st.session_state.roast_count > 0:

        st.caption(
            f"🔥 You survived "
            f"{st.session_state.roast_count} "
            f"playful challenge question(s)."
        )

    else:

        st.caption(
            "😇 No roasting questions were needed!"
        )

    st.write("")

    if st.button(
        "🔄 Start New Interview",
        use_container_width=True,
    ):

        st.session_state.messages = []

        st.session_state.interview_started = False

        st.session_state.interview_finished = False

        st.session_state.question_number = 0

        st.session_state.roast_count = 0

        st.session_state.answers = []

        st.rerun()