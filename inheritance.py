# Base class
class Butterfly:
    def __init__(self, name, color, stage):
        self.name = name
        self.color = color
        self.stage = stage  # e.g., Cocoon, Emergence, Flight

    def describe(self):
        return f"{self.name} is a {self.color} butterfly in the {self.stage} stage."

    def transform(self):
        stages = ["Cocoon", "Emergence", "Flight", "Reflection"]
        current_index = stages.index(self.stage)
        if current_index < len(stages) - 1:
            self.stage = stages[current_index + 1]
        return f"{self.name} has transformed into the {self.stage} stage."


# Subclass with encapsulation
class Monarch(Butterfly):
    def __init__(self, name, color, stage, wingspan):
        super().__init__(name, color, stage)
        self.__wingspan = wingspan 

    def get_wingspan(self):
        return f"{self.name} has a wingspan of {self.__wingspan} cm."

    def transform(self):
        if self.stage == "Flight":
            self.stage = "Reflection"
        else:
            self.stage = "Flight"
        return f"{self.name} (Monarch) gracefully enters the {self.stage} stage."


# Example on how to use the classes
luna = Butterfly("Luna", "violet", "Cocoon")
print(luna.describe())
print(luna.transform())

sol = Monarch("Sol", "orange", "Emergence", 12)
print(sol.describe())
print(sol.get_wingspan())
print(sol.transform())
