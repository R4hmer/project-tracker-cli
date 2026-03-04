class Project:
    id_counter = 1

    def __init__(self, title, description, due_date, user_id):
        self._id = Project.id_counter
        Project.id_counter += 1
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user_id = user_id
        self.tasks = []

    @property
    def id(self):
        return self._id

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "user_id": self.user_id
        }

    def __str__(self):
        return f"{self.id} - {self.title} (Due: {self.due_date})"