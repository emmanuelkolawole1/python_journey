class BaseAssistant:
    def __init__(self, name, tokens_used=0):
        self.name = name
        self.tokens_used = tokens_used

    def describe(self):
        return f"Assistant '{self.name}' has used {self.tokens_used} tokens."

    def __add__(self, other):
        combined_name = f"{self.name} & {other.name}"
        total_tokens = self.tokens_used + other.tokens_used
        return BaseAssistant(combined_name, total_tokens)


class CodeAssistant(BaseAssistant):
    def __init__(self, name, language, tokens_used=0):
        super().__init__(name, tokens_used)
        self.language = language

    def code_summary(self):
        return f"{self.name} writes {self.language} (Tokens: {self.tokens_used})"


def main():
    writer = BaseAssistant("EssayWriter", 400)
    coder = CodeAssistant("PyCoder", "Python", 600)
    print(writer.describe())
    print(coder.describe())
    print(coder.code_summary())
    team = writer + coder
    print(team.describe())


if __name__ == "__main__":
    main()
