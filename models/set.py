class Set:
    def __init__(self, id, type, weight, reps, duration, rpe, segment_id):
        self.id = id
        self.type = type
        self.weight = weight
        self.reps = reps
        self.duration = duration
        self.rpe = rpe
        self.segment_id = segment_id

    def __repr__(self):
        return f"Set(id={self.id}, type={self.type}, weight={self.weight}, reps={self.reps}, duration={self.duration}, rpe={self.rpe}, segment_id={self.segment_id})"

    def get_as_dict(self):
        set_dict = {
            "type": self.type,
            "weight": self.weight,
            "reps": self.reps,
            "duration": self.duration,
            "rpe": self.rpe,
            "segment_id": self.segment_id
        }
        if self.id is not None:
            set_dict["id"] = self.id
        return set_dict