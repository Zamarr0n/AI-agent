import sys
from google import genai
from google.genai import types
from functions.schema_functions import available_functions
from prompt import system_prompt
from functions.call_function import call_function


verbose = "--verbose" in sys.argv

def generate_content( client, messages, available_functions):
    response = client.models.generate_content(
        model = 'gemini-2.0-flash-001',
        contents = messages,
        config = types.GenerateContentConfig(
        tools = [available_functions], 
        system_instruction = system_prompt ,
        ),
    )
    if response.candidates:
            for candidate in response.candidates:
                 messages.append(candidate.content)
                        
                    
            if not response.function_calls and response.text:
                return response.text
                
            function_responses = [] ## list where we save the value of each function call response

            for function_call in response.function_calls: 
                function_response = call_function(function_call, verbose)

                if(not function_response.parts or not function_response.parts[0].function_response):
                    raise Exception("empty function call result")
                        
                if verbose: ## checks if the keyword "verbose" is wrote
                    print(f"-> {function_response.parts[0].function_response.response}")
                        
                function_responses.append(function_response.parts[0])

            if not function_responses:
                raise Exception("no function responses generated, exiting.")
                        
            messages.append(types.Content(role="user", parts = function_responses))
        