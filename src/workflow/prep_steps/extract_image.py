from langchain.messages import HumanMessage
from services.gemini_setup import get_gemini_endpoint
from pydantic import BaseModel


class InmateInfo(BaseModel):
    name: str
    inmate_id: str
    facility_name: str


def extract_inmate_info(state):
    """
    Extract inmate information from the image using Gemini vision capabilities.

    Parameters
    ----------
    state : dict
        The current state containing 'img_base64'.

    Returns
    -------
    dict
        Updated state with 'inmate_info' as a dictionary.
    """

    # 1) Initialize LLM
    llm = get_gemini_endpoint("gemini-2.5-flash-lite", temperature=0.2)

    # 2) Structured output setup
    llm_structured = llm.with_structured_output(
        schema=InmateInfo.model_json_schema(), method="json_schema"
    )

    # 3) Invoke LLM with image
    image_base64 = state["img_base64"]
    image_url = f"data:image/jpeg;base64,{image_base64}"

    llm_response = llm_structured.invoke(
        [
            HumanMessage(
                content=[
                    {
                        "type": "text",
                        "text": (
                            "Extract information from the address in the upper left of the envelope. "
                            "Provide full name, inmate ID, and facility name as a JSON dict with the "
                            " keys 'name', 'inmate_id', and 'facility_name'. Note that this is handwritten text,"
                            "so be extra discerning when extracting the information, especially the inmate ID."
                        ),
                    },
                    {
                        "type": "image_url",
                        "image_url": {"url": image_url},
                    },
                ]
            )
        ]
    )

    return {"inmate_info": llm_response}
