class Workout:
    def __init__(self, id, title, start_time, updated_at, notes, object_id, routine_id, end_time):
        self.id = id
        self.title = title
        self.start_time = start_time
        self.updated_at = updated_at
        self.end_time = end_time
        self.notes = notes
        self.object_id = object_id
        self.routine_id = routine_id

    def __repr__(self):
        return f"Workout(id={self.id}, title='{self.title}', start_time={self.start_time}, updated_at={self.updated_at}, end_time={self.end_time}, notes='{self.notes}' object_id={self.object_id}, routine_id={self.routine_id})"
    
    def get_as_dict(self):
        workout_dict = {
            "title": self.title,
            "start_time": self.start_time,
            "updated_at": self.updated_at,
            "end_time": self.end_time,
            "notes": self.notes,
            "object_id": self.object_id,
            "routine_id": self.routine_id
        }

        if self.id is not None:
            workout_dict["id"] = self.id
        return workout_dict