import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(timeout=20.0)


def generate_explanation(results: dict) -> str:
    evidence = {
        "dataset": results["dataset"],
        "quality_score": results["quality_score"],
        "overall_status": results["overall_status"],
        "total_issues": results["total_issues"],
        "rules": results["rules"],
    }

    prompt = f"""
You are a senior data quality engineer.

Use ONLY the deterministic evidence below.
Do not invent counts, metrics, or unsupported facts.

Evidence:
{json.dumps(evidence, indent=2)}

Return:
1. Root-cause assessment
2. Three highest-priority problems
3. Remediation recommendations

Keep the response concise.
"""

    try:
        response = client.responses.create(
            model="gpt-5.6-luna",
            input=prompt,
        )

        return response.output_text

    except Exception as e:
        return f"LLM request failed: {type(e).__name__}: {str(e)}"