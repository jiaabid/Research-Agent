from google.genai import types
from model import content_generator
from websearch import web_search

# configuration of an agent
config = types.GenerateContentConfig(
    tools=[web_search],
    system_instruction=(
        "You are a research_agent. Use web_search to gather "
        "information before answering. Give a clear summary."
    ),
)


def run_agent(question, max_steps=5):
    contents = [types.Content(role="user", parts=[types.Part(text=question)])]

    for step in range(max_steps):
        response = content_generator(contents, config)

        # tracking the tokens
        usage = response.usage_metadata
        print(
            f"[Step {step+1}] Tokens — prompt: {usage.prompt_token_count}, "
            f"output: {usage.candidates_token_count}, "
            f"total: {usage.total_token_count}"
        )

        part = response.candidates[0].content.parts[0]

        # it wont work if AutomaticFunctionCalling is not disabled direct skipped to else
        if part.function_call:
            fc = part.function_call
            print(f"\n[Step {step+1}] Model wants to call: {fc.name}({dict(fc.args)})")
            contents.append(response.candidates[0].content)
            result = web_search(**fc.args)
            print(f"[Tool] Got results.")

            contents.append(
                types.Content(
                    role="user",
                    parts=[
                        types.Part(
                            function_response=types.FunctionResponse(
                                name=fc.name, response={"result": result}
                            )
                        )
                    ],
                )
            )
        else:
            print(f"\nAnswer:")
            return part.text
    return "Ran out of steps"
