from langchain.messages import HumanMessage
from services.gemini_setup import get_gemini_endpoint
from pydantic import BaseModel
from typing import Literal


class PrisonInfo(BaseModel):
    level: Literal["Federal", "State", "Other"]
    name: str
    state: Literal[
        "AL",
        "AK",
        "AZ",
        "AR",
        "CA",
        "CO",
        "CT",
        "DE",
        "FL",
        "GA",
        "HI",
        "ID",
        "IL",
        "IN",
        "IA",
        "KS",
        "KY",
        "LA",
        "ME",
        "MD",
        "MA",
        "MI",
        "MN",
        "MS",
        "MO",
        "MT",
        "NE",
        "NV",
        "NH",
        "NJ",
        "NM",
        "NY",
        "NC",
        "ND",
        "OH",
        "OK",
        "OR",
        "PA",
        "RI",
        "SC",
        "SD",
        "TN",
        "TX",
        "UT",
        "VT",
        "VA",
        "WA",
        "WV",
        "WI",
        "WY",
    ]


def prison_lookup(state):
    """
    Use search to determine the category of the prison based on prison name.

    Parameters
    ----------
    state : dict
        The current state containing 'inmate_info' with a 'facility_name' key.

    Returns
    -------
    dict
        Updated state with 'prison_info' as a dictionary.
    """
    llm = get_gemini_endpoint("gemini-2.5-flash-lite", temperature=0.2)
    llm_structured = llm.with_structured_output(
        schema=PrisonInfo.model_json_schema(), method="json_schema"
    )

    llm_response = llm_structured.invoke(
        [
            HumanMessage(
                content=[
                    {
                        "type": "text",
                        "text": (
                            "Use search to determine the category and location of the prison based on the facility name. "
                            "Return the JSON dict only with no preamble or explanation. Do not include ```json tags."
                            "Provide the information as a JSON dict with the keys:"
                            "*'name', "
                            "*'category' as one of ['Federal', 'State', 'County', 'Unknown'], "
                            "* 'state' as the two-letter state abbreviation."
                            ""
                            "If the facility name is not found, respond with 'Unknown' for all fields."
                            ""
                            f"Facility Name: {state['inmate_info']['facility_name']}"
                        ),
                    }
                ]
            )
        ]
    )

    return {"prison_info": llm_response}
