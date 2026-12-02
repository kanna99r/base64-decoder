import argparse
import base64


def main():
    parser = argparse.ArgumentParser(description='Base64 decoder')
    parser.add_argument("text", type=str)
    args = parser.parse_args()
    text = args.text
    try:
        result = base64.b64decode(text, validate=True).decode("utf-8")
    except (ArithmeticError, ValueError) as error:
        parser.error(str(error))
    print(result)


if __name__ == "__main__":
    main()
