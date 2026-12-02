
"""
PROMPT ENGINEERING & AI PRODUCTIVITY TOOLKIT
Internship Module: 07/12/2026 - 11/12/2026

Features:
1. Zero-shot prompting
2. Few-shot prompting
3. Role-based prompting
4. Context and instruction prompting
5. Structured JSON output
6. Text summarization
7. Text classification
8. Email generation
9. Resume assistance
10. Coding and debugging assistance
11. Prompt evaluation and testing reports
"""

import json
import re
from datetime import datetime


# ==========================================================
# 1. PROMPT ENGINEERING ENGINE
# ==========================================================

class PromptEngine:

    def zero_shot(self, task, text):
        """Generate a prompt without examples."""
        return f"""
Task: {task}

Input:
{text}

Provide an accurate and clear response.
"""

    def few_shot(self, task, examples, new_input):
        """Generate a prompt using example inputs and outputs."""
        prompt = f"Task: {task}\n\nExamples:\n"

        for example_input, example_output in examples:
            prompt += f"Input: {example_input}\n"
            prompt += f"Output: {example_output}\n\n"

        prompt += f"New Input: {new_input}\nOutput:"
        return prompt

    def role_based(self, role, task, context):
        """Create a role-based prompt."""
        return f"""
You are an expert {role}.

Context:
{context}

Task:
{task}

Instructions:
- Be accurate.
- Use simple language.
- Provide structured results.
"""

    def structured_prompt(self, task, text):
        """Request structured JSON output."""
        return f"""
Task: {task}

Input:
{text}

Return the result as valid JSON.
Do not include Markdown code fences.
"""


# ==========================================================
# 2. TEXT SUMMARIZATION
# ==========================================================

def summarize_text(text, max_sentences=3):

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    summary = sentences[:max_sentences]

    return " ".join(summary)


# ==========================================================
# 3. TEXT CLASSIFICATION
# ==========================================================

def classify_text(text):

    positive_words = [
        "good", "great", "excellent", "happy",
        "amazing", "love", "wonderful", "success"
    ]

    negative_words = [
        "bad", "poor", "terrible", "sad",
        "hate", "worst", "failure", "problem"
    ]

    words = re.findall(r'\b\w+\b', text.lower())

    positive_score = sum(word in positive_words for word in words)
    negative_score = sum(word in negative_words for word in words)

    if positive_score > negative_score:
        category = "Positive"
    elif negative_score > positive_score:
        category = "Negative"
    else:
        category = "Neutral"

    return {
        "text": text,
        "classification": category,
        "positive_score": positive_score,
        "negative_score": negative_score
    }


# ==========================================================
# 4. EMAIL GENERATOR
# ==========================================================

def generate_email(receiver, subject, purpose):

    return f"""
To: {receiver}

Subject: {subject}

Dear {receiver},

I hope you are doing well.

I am writing to you regarding {purpose}.

Please let me know if any additional information is required.

Thank you for your time and consideration.

Best Regards,
Your Name
"""


# ==========================================================
# 5. RESUME ASSISTANT
# ==========================================================

def resume_assistant(name, skills, education, projects):

    return f"""
RESUME

Name: {name}

EDUCATION
{education}

TECHNICAL SKILLS
{skills}

PROJECTS
{projects}

CAREER OBJECTIVE
Motivated individual interested in technology,
software development, and continuous learning.
"""


# ==========================================================
# 6. CODING ASSISTANT
# ==========================================================

def coding_assistant(language, requirement):

    return f"""
CODING TASK

Programming Language: {language}

Requirement:
{requirement}

Instructions:
1. Write clean and readable code.
2. Use meaningful variable names.
3. Add comments where necessary.
4. Handle possible errors.
5. Explain the implementation.
"""


# ==========================================================
# 7. DEBUGGING ASSISTANT
# ==========================================================

def debugging_assistant(code, error):

    return f"""
DEBUGGING REQUEST

Code:
{code}

Error:
{error}

Analyze the following:
1. Identify the error.
2. Explain the root cause.
3. Provide corrected code.
4. Suggest prevention methods.
"""


# ==========================================================
# 8. RESEARCH ASSISTANT
# ==========================================================

def research_assistant(topic):

    return f"""
RESEARCH TOPIC: {topic}

Prepare a structured research report containing:

1. Introduction
2. Background
3. Key Concepts
4. Applications
5. Advantages
6. Limitations
7. Conclusion
8. References to verify

Do not invent references or unsupported facts.
"""


# ==========================================================
# 9. PROMPT EVALUATION SYSTEM
# ==========================================================

def evaluate_prompt(prompt):

    score = 0
    checks = {}

    checks["Has instructions"] = len(prompt.strip()) > 20
    checks["Has context"] = "context" in prompt.lower()
    checks["Has task"] = "task" in prompt.lower()
    checks["Has constraints"] = (
        "must" in prompt.lower()
        or "should" in prompt.lower()
        or "format" in prompt.lower()
    )

    for result in checks.values():
        if result:
            score += 25

    return {
        "prompt": prompt,
        "score": score,
        "checks": checks,
        "evaluation": (
            "Good prompt structure"
            if score >= 75
            else "Prompt needs improvement"
        )
    }


# ==========================================================
# 10. INTERACTIVE AI PRODUCTIVITY TOOLKIT
# ==========================================================

engine = PromptEngine()

def main():

    while True:

        print("\n" + "=" * 55)
        print("       AI PRODUCTIVITY TOOLKIT")
        print("=" * 55)

        print("""
1. Zero-shot Prompting
2. Few-shot Prompting
3. Role-based Prompting
4. Structured JSON Prompt
5. Text Summarization
6. Text Classification
7. Email Generator
8. Resume Assistant
9. Coding Assistant
10. Debugging Assistant
11. Research Assistant
12. Evaluate a Prompt
0. Exit
""")

        choice = input("Select an option: ").strip()

        if choice == "1":

            task = input("Enter task: ")
            text = input("Enter input text: ")

            print(engine.zero_shot(task, text))

        elif choice == "2":

            examples = [
                ("I love this product", "Positive"),
                ("This product is terrible", "Negative")
            ]

            new_input = input("Enter a new sentence: ")

            print(engine.few_shot(
                "Classify sentiment",
                examples,
                new_input
            ))

        elif choice == "3":

            role = input("Enter AI role: ")
            task = input("Enter task: ")
            context = input("Enter context: ")

            print(engine.role_based(role, task, context))

        elif choice == "4":

            task = input("Enter task: ")
            text = input("Enter input: ")

            print(engine.structured_prompt(task, text))

        elif choice == "5":

            text = input("Enter text to summarize: ")

            print("\nSummary:")
            print(summarize_text(text))

        elif choice == "6":

            text = input("Enter text to classify: ")

            result = classify_text(text)

            print(json.dumps(result, indent=4))

        elif choice == "7":

            receiver = input("Receiver: ")
            subject = input("Subject: ")
            purpose = input("Email purpose: ")

            print(generate_email(receiver, subject, purpose))

        elif choice == "8":

            name = input("Name: ")
            skills = input("Skills: ")
            education = input("Education: ")
            projects = input("Projects: ")

            print(resume_assistant(
                name, skills, education, projects
            ))

        elif choice == "9":

            language = input("Programming language: ")
            requirement = input("Coding requirement: ")

            print(coding_assistant(language, requirement))

        elif choice == "10":

            code = input("Enter code: ")
            error = input("Enter error message: ")

            print(debugging_assistant(code, error))

        elif choice == "11":

            topic = input("Enter research topic: ")

            print(research_assistant(topic))

        elif choice == "12":

            prompt = input("Enter prompt to evaluate: ")

            result = evaluate_prompt(prompt)

            print(json.dumps(result, indent=4))

        elif choice == "0":

            print("Thank you for using AI Productivity Toolkit!")
            break

        else:

            print("Invalid option. Please try again.")


# ==========================================================
# 11. EXECUTION
# ==========================================================

if __name__ == "__main__":

    print("AI Productivity Toolkit Initialized")
    print("Date:", datetime.now().strftime("%d-%m-%Y"))

    main()
