import os
from browser_use_sdk import BrowserUse
from langchain.tools import tool
from tools.tool_config import FEDERAL_SKILL_ID


client = BrowserUse(api_key=os.getenv("BROWSERUSE_API_KEY"))


@tool(
    description="Check whether an inmate exists in the federal prison database by providing a prisoner ID."
)
def federal_level_verify_tool(inmate_id: str) -> str:
    """Tool for the agent to verify inmate information at the federal level using a browser-use predefined skill
    that uses a web interface to search the federal inmate database.

    Parameters
    ----------
    inmate_id : str
        The inmate ID to search for.

    Returns
    -------
    str
        The result of the federal inmate search.
    """

    try:
        result = client.skills.execute_skill(
            skill_id=FEDERAL_SKILL_ID,
            parameters={
                "inmate_id": inmate_id,
                "limit": 10,
            },
        )

        return result
    except Exception as e:
        print(
            f"Error in federal level verify tool for federal search using inmate ID {inmate_id}: {e}"
        )
        return "Error"
