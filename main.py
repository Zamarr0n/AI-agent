import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.schema_functions import available_functions
from prompt import system_prompt
from genertate_content import generate_content

load_dotenv()

def main():

    api_key = os.environ.get("GEMENI_API_KEY")


    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
    ]


    ## verbose = "--verbose" in sys.argv

    if sys.argv[1]:
        iters = 0 
        while True:
            iters += 1
            if iters == 20:
                    print("Maximum iterations reached, exiting.")
                    sys.exit(1)
            try:
                response = generate_content(client, messages, available_functions)

                if response:                 
                    print(response)
                    break

            except Exception as e:
                print(f"Error in genertating content: {e}")
                break
                
    else:
        print(sys.exit(1))


if __name__ == "__main__":
    main()


