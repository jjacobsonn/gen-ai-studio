import argparse
import base64
import os
import time

import requests


def get_result(querystring):
    url = "https://api.bfl.ml/v1/get_result"
    while True:
        r = requests.get(url, params=querystring)
        time.sleep(0.1)
        if r.json()["status"] == "Ready":
            print(" | Done!", end=" ")
            break
        else:
            print(".", end="", flush=True)

    print("| Downloading...")
    response = requests.get(r.json()["result"]["sample"])
    if response.status_code == 200:
        with open("/home/sthom/pics/flux-gen.png", "wb") as f:
            f.write(response.content)


def main():
    # Create a parser
    parser = argparse.ArgumentParser(description="A simple script to generate images with flux.")

    # Add arguments
    parser.add_argument(
        "--model",
        choices=["dev", "pro", "ultra"],
        default="dev",
        help="Choose a model.",
    )

    parser.add_argument("--upsampling", type=bool, default=False, help="Prompt AI Upsampling")
    parser.add_argument("--safety", type=int, default=6, help="Safety Tolerance 1 to 6")
    parser.add_argument("--image", type=str, default="", help="Image to use")
    parser.add_argument("--width", type=int, default=1440, help="Width of Image")
    parser.add_argument("--height", type=int, default=1440, help="Height of Image")
    parser.add_argument("--steps", type=int, default=30, help="Number of steps 1-50")
    parser.add_argument("--guidance", type=float, default=3, help="Guidance to prompt 1.5 to 5")
    parser.add_argument("--aspect", type=str, default="2:1", help="Aspect Ratio")
    parser.add_argument("--raw", action="store_true", help="Raw Mode")

    # Parse the arguments
    args, other = parser.parse_known_args()

    payload = {
        "prompt": " ".join(other),
        "prompt_upsampling": args.upsampling,
        "safety_tolerance": args.safety,
        "output_format": "png",
    }

    # Read the image in binary mode
    if args.image:
        with open(args.image, "rb") as f:
            image_data = f.read()

        # Encode the binary data to base64
        base64_encoded = base64.b64encode(image_data)

        # Convert the base64 bytes to a string
        base64_string = base64_encoded.decode("utf-8")

        payload["image_prompt"] = base64_string

    # Branching logic
    if args.model == "dev":
        url = "https://api.bfl.ml/v1/flux-dev"

        payload["width"] = args.width
        payload["height"] = args.height
        payload["steps"] = args.steps
        payload["guidance"] = args.guidance

        headers = {"Content-Type": "application/json", "X-Key": os.getenv("BFL_API_KEY")}

        r = requests.post(url, json=payload, headers=headers)

        url = "https://api.bfl.ml/v1/get_result"

        querystring = {"id": r.json()["id"]}
        get_result(querystring)

    if args.model == "ultra":
        url = "https://api.bfl.ml/v1/flux-pro-1.1-ultra"

        payload["aspect_ratio"] = args.aspect
        payload["image_prompt_strength"] = 0.2
        if args.raw:
            payload["raw"] = True

        headers = {"Content-Type": "application/json", "X-Key": os.getenv("BFL_API_KEY")}

        r = requests.post(url, json=payload, headers=headers)

        url = "https://api.bfl.ml/v1/get_result"

        querystring = {"id": r.json()["id"]}
        get_result(querystring)


if __name__ == "__main__":
    main()
