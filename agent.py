ai_command = input("Command: ")
ai_command = ai_command.strip().lower()

match ai_command:
    case "summarize" | "condense":
        print("Activating: Text Summarization Model")
    case "code" | "debug":
        print("Activating: Code Generation Model")
    case "image" | "draw":
        print("Activating: Diffusion Image Model")
    case _:
        print("Unknown command. Activating: General Fallback Model")
