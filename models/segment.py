class Segment:
    def __init__(self, id, notes, workout_id, exercise_id):
        self.id = id
        self.notes = notes
        self.workout_id = workout_id
        self.exercise_id = exercise_id

    def __repr__(self):
        return f"Segment(id={self.id}, notes='{self.notes}', workout_id={self.workout_id}, exercise_id={self.exercise_id})"
    
    def get_as_dict(self):
        segment_dict = {
            "notes": self.notes,
            "workout_id": self.workout_id,
            "exercise_id": self.exercise_id
        }
        if self.id is not None:
            segment_dict["id"] = self.id
        return segment_dict