from langchain.messages import HumanMessage
from services.gemini_setup import get_gemini_endpoint
from langchain.messages import SystemMessage
from workflow.tools.state_tools import make_state_level_verify_tool
from workflow.tools.federal_tool import federal_level_verify_tool
from langchain.agents import create_agent


def verify_inmate(state):
    """Uses a single pass through an agent to verify inmate information.
    Tools are dynamically created based on the prison state.

    Parameters
    ----------
    state : dict
        The current state containing 'inmate_info' and 'prison_info'.
    Returns
    -------
    dict
        Updated state with 'graph_output' as a string.

    """

    # 1) tool func definitions

    # state tool based on prison state
    state_level_verify_tool = make_state_level_verify_tool(
        state["prison_info"]["state"]
    )

    # 2) Initialize LLM
    llm = get_gemini_endpoint("gemini-2.5-flash", temperature=0.2)

    # 3) Build agent
    agent = create_agent(
        model=llm, tools=[federal_level_verify_tool, state_level_verify_tool]
    )

    # 4) Load system prompt
    with open("workflow/prompts/verifier_prompt.txt", "r") as f:
        system_prompt = f.read()

    messages = {
        "messages": [
            SystemMessage(content=system_prompt),
            HumanMessage(
                content=(
                    "Inmate Information:"
                    f"Name: {state['inmate_info']['name']}, "
                    f"Inmate ID: {state['inmate_info']['inmate_id']}, "
                    f"Facility Name: {state['inmate_info']['facility_name']}, "
                    f"Prison Category: {state['prison_info']['level']}, "
                    f"Prison State: {state['prison_info']['state']}"
                )
            ),
        ]
    }

    response = agent.invoke(messages)
    output = response["messages"][-1].content

    output += " Thank you for using the PLP Verifier Service, and thank you for being a volunteer!"

    return {"graph_output": output}
