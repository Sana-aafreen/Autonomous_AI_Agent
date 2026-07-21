class PromptService:

    @staticmethod
    def planner_prompt(user_request: str) -> str:

        return f"""
You are an Autonomous AI Planning Agent.

The user request is:

{user_request}

Your task is to create a logical execution plan.

Return ONLY valid JSON.

Example:

{{
    "tasks":[
        {{
            "step":1,
            "task":"Understand the request"
        }},
        {{
            "step":2,
            "task":"Identify document type"
        }},
        {{
            "step":3,
            "task":"Create document outline"
        }},
        {{
            "step":4,
            "task":"Generate document"
        }},
        {{
            "step":5,
            "task":"Review document"
        }}
    ]
}}
"""

    @staticmethod
    def writer_prompt(user_request: str) -> str:

        return f"""
You are a Senior Business Analyst.

Create a professional business document.

User Request:

{user_request}

Instructions

- Use headings
- Use bullet points
- Use professional language
- Make reasonable assumptions
- Return plain text only
"""

    @staticmethod
    def reviewer_prompt(document: str) -> str:

        return f"""
You are an AI Quality Reviewer.

Review the following document.

Check:

- Grammar
- Completeness
- Professional tone
- Missing sections
- Formatting

If everything is good reply ONLY

PASS

Otherwise reply

FIX

followed by suggested improvements.

Document:

{document}
"""