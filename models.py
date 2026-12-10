models = {
    "gpt-4o": "$2.50",
    "gpt-4o-mini": "$0.15",
    "claude-3-5-sonnet": "$3.00",
    "gemini-1-5-flash": "$0.075",
    "llama-3-3": "$0.20",
}
model = input("Model: ").strip().lower()
if model in models:
    price = models[model]
    print(f"Price per 1M tokens: {price}")
else:
    print("Model not found in catalog")
