from dataclasses import dataclass

@dataclass
class User:
    id: str
    name: str
    email: str

    def __post_init__(self):
        if "@" not in self.email:
            raise ValueError("Invalid email format")