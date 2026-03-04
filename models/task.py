class Task:
    id_counter = 1

    def __init__(self, title, project_id, assigned_to):
        self._id = Task.id_counter
        Task.id_counter += 1
        self.title = title
        self.status = "Pending"
        self.project_id = project_id
        self.assigned_to = assigned_to

    @property
    def id(self):
        return self._id

    def complete(self):
        self.status = "Completed"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "project_id": self.project_id,
            "assigned_to": self.assigned_to
        }

    def __str__(self):
        return f"{self.id} - {self.title} [{self.status}]"