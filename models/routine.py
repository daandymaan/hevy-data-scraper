class Routine:
    def __init__(self, id, object_id, title, created_at, updated_at):
        self.id = id
        self.object_id = object_id
        self.title = title
        self.created_at = created_at
        self.updated_at = updated_at

    def __repr__(self):
        return f"Model(id={self.id}, object_id={self.object_id}, title='{self.title}', created_at={self.created_at}, updated_at={self.updated_at})"
    
    def get_as_dict(self):
        routine_dict = {
            "object_id": self.object_id,
            "title": self.title,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }

        if self.id is not None:
            routine_dict["id"] = self.id
        return routine_dict