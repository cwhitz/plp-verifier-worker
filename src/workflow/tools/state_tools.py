from browser_use_sdk import BrowserUse
from langchain.tools import tool
from workflow.tools.tool_config import STATE_SKILL_IDS

client = BrowserUse(api_key="bu_2aDhU8sDsSuwXWy8mu-5W56cpjWDNCLUBgy04r-3vzs")

def make_state_level_verify_tool(prison_state: str):
    """Factory function to create a state-level verify tool based on the prison state."""

    @tool(
        description=f"Check whether an inmate exists in the {prison_state} prison database."
    )
    def state_level_verify_tool(inmate_id: str) -> str:
        """Tool for the agent to verify inmate information at the state level using a browser-use predefined skill."""
        state_skill_id = STATE_SKILL_IDS.get(prison_state)

        try:
            result = client.skills.execute_skill(
                skill_id=state_skill_id,
                parameters={
                    "inmate_id": inmate_id,
                    "limit": 10,
                },
            )

            print(
                f"State level verify tool result for state {prison_state} and inmate ID {inmate_id}: {result}"
            )
            return result
        
        except Exception as e:
            print(
                f"Error in state level verify tool for state {prison_state} and inmate ID {inmate_id}: {e}"
            )
            return "Error"

    return state_level_verify_tool
