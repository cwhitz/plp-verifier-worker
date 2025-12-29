from lambda_handler import handler

handler(
    event={
        "img_url": "https://i.ibb.co/DHNFhgk4/PXL-20251218-235516043.jpg",
        "user_input": "Please extract the inmate information from the image.",
    },
    context={},
)
