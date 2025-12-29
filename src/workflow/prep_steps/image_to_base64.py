import base64
import requests


def image_to_base64(state):
    """
    Convert an image from a URL to a base64-encoded string.

    Parameters
    ----------
    state : dict
        The current state containing 'img_url'.
    Returns
    -------
    dict
        Updated state with 'img_base64'.
    """
    img_url = state["img_url"]
    response = requests.get(img_url)
    image_bytes = response.content
    image_base64 = base64.b64encode(image_bytes).decode("utf-8")

    return {"img_base64": image_base64}
