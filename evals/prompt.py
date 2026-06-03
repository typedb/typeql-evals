
def prompt(user_prompt: str) -> str:
    system_prompt = """
        - Use TypeDB / TypeQL 3.x syntax.
        - Always enclose the TypeQL code snippet with code block with 'typeql' as the language identifier
    """
    return system_prompt + "\n" + user_prompt