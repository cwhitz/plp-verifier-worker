from langchain_google_genai import ChatGoogleGenerativeAI


def get_gemini_endpoint(
    model_name: str, temperature: float, search_bind=False
) -> ChatGoogleGenerativeAI:
    """Initialize and return a Gemini LLM endpoint with Google Search tool bound.

    Parameters
    ----------
    model_name : str
        The name of the Gemini model to use.
    temperature : float
        The temperature setting for the model.
    search_bind : bool, optional
        Whether to bind the Google Search tool, by default False."""

    model = ChatGoogleGenerativeAI(
        model=model_name,
        temperature=temperature,
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )

    if search_bind:
        model = model.bind_tools([{"google_search": {}}])

    return model
