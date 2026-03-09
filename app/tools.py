import asyncio
import json
from typing import Any

from agents import function_tool
from crawl4ai import AsyncWebCrawler
from ddgs import DDGS


def _safe_lower(value: str) -> str:
    return value.strip().lower()


@function_tool
def search_scholarship_links(
    destination_country: str,
    degree_level: str,
    field_of_study: str,
) -> str:
    """
    Search scholarship links once using DDGS.
    Returns a small structured list of results.
    """
    query = f"{degree_level} {field_of_study} scholarship in {destination_country}"

    try:
        results = DDGS().text(query, max_results=5)
    except Exception as error:
        return json.dumps(
            {
                "query": query,
                "results": [],
                "error": f"Search failed: {str(error)}",
            },
            ensure_ascii=False,
        )

    items = []
    for item in results:
        url = item.get("href", "")
        title = item.get("title", "")
        snippet = item.get("body", "")

        if not url:
            continue

        items.append(
            {
                "title": title,
                "url": url,
                "snippet": snippet,
            }
        )

    return json.dumps(
        {
            "query": query,
            "count": len(items),
            "results": items[:5],
        },
        ensure_ascii=False,
    )


@function_tool
def extract_scholarship_details(url: str) -> str:
    """
    Extract detailed scholarship information from a specific scholarship page URL
    using Crawl4AI.
    """

    async def run() -> str:
        async with AsyncWebCrawler() as crawler:
            result: Any = await crawler.arun(url=url)
            return result.markdown

    try:
        markdown = asyncio.run(run())
    except Exception as error:
        return json.dumps(
            {"error": f"Scholarship detail extraction failed: {str(error)}"},
            ensure_ascii=False,
        )

    return json.dumps(
        {
            "url": url,
            "content": markdown[:8000],
        },
        ensure_ascii=False,
    )


@function_tool
def score_scholarship_match(user_profile: str, scholarship_summary: str) -> str:
    """
    Estimate how well a scholarship matches the user's profile and preferences.
    """
    score = 50
    reasons = []

    profile = _safe_lower(user_profile)
    scholarship = _safe_lower(scholarship_summary)

    if "master" in profile and "master" in scholarship:
        score += 15
        reasons.append("Degree level appears aligned")

    if "phd" in profile and "phd" in scholarship:
        score += 15
        reasons.append("Degree level appears aligned")

    if "france" in profile and "france" in scholarship:
        score += 10
        reasons.append("Destination country appears aligned")

    if "fully funded" in profile and (
        "fully funded" in scholarship
        or "full scholarship" in scholarship
        or "tuition" in scholarship
    ):
        score += 10
        reasons.append("Funding preference may be aligned")

    if "ai" in profile and ("ai" in scholarship or "artificial intelligence" in scholarship):
        score += 15
        reasons.append("Field of study appears aligned")

    if "computer science" in profile and "computer science" in scholarship:
        score += 15
        reasons.append("Field of study appears aligned")

    if not reasons:
        reasons.append("Limited explicit overlap was detected from the available information")

    if score > 100:
        score = 100

    return json.dumps(
        {
            "score": score,
            "reasons": reasons,
        },
        ensure_ascii=False,
    )


@function_tool
def generate_application_checklist(scholarship_name: str) -> str:
    """
    Generate an application checklist for a scholarship.
    """
    name = _safe_lower(scholarship_name)

    checklist = [
        "Prepare CV or resume",
        "Prepare academic transcript",
        "Prepare diploma or proof of enrollment",
        "Prepare motivation letter or personal statement",
        "Request recommendation letters",
        "Prepare passport or identification document",
        "Prepare language certificate such as IELTS, TOEFL, or DELF if needed",
        "Check the official deadline and submission portal",
    ]

    if "eiffel" in name:
        checklist.append("Confirm whether nomination must be submitted through the host institution")

    if "erasmus" in name:
        checklist.append("Check consortium-specific application requirements and partner universities")

    if "phd" in name or "doctoral" in name:
        checklist.append("Prepare research proposal and contact potential supervisor if required")

    return json.dumps(
        {
            "scholarship_name": scholarship_name,
            "checklist": checklist,
        },
        ensure_ascii=False,
    )