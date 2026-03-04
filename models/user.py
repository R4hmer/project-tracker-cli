class User:
    id_counter = 1

    def __init__(self, name, email):
        self._id = User.id_counter
        User.id_counter += 1
        self._name = name
        self._email = email
        self.projects = []

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    def __str__(self):
        return f"{self.id} - {self.name} ({self.email})"