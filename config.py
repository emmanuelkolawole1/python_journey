class AgentConfig:
    def __init__(self, model_name, temperature=0.7):
        self.model_name = model_name
        self.temperature = temperature

    @property
    def model_name(self):
        return self._model_name

    @model_name.setter
    def model_name(self, model_name):
        model_name = model_name.strip().lower()
        if model_name not in ["gpt-4o", "claude-3-5", "gemini-flash"]:
            raise ValueError("Unsupported model")
        self._model_name = model_name

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, temperature):
        if temperature < 0.0 or temperature > 2.0:
            raise ValueError("Temperature must be  between 0.0 and 2.0")
        self._temperature = temperature

    def __str__(self):
        return f"Agent(model={self.model_name}, temp={self.temperature})"


def main():
    agent = AgentConfig("GPT-4o", 0.5)
    print(agent)
    agent.temperature = 1.5
    print(agent)
    try:
        agent.temperature = 5.0
    except ValueError:
        print("Caught illegal update!")


if __name__ == "__main__":
    main()
