import re


class Exercise:
    def __init__(self, id, name, type, object_id):
        self.id = id
        self.name = name
        self.type = type
        self.object_id = object_id

    def __repr__(self):
        return f"Exercise(id={self.id}, name='{self.name}', type='{self.type}' object_id={self.object_id})"
    
    def get_as_dict(self):
        exercise_dict = {
            "name": self.name,
            "type": self.type,
            "object_id": self.object_id
        }

        if self.id is not None:
            exercise_dict["id"] = self.id
        return exercise_dict
        
