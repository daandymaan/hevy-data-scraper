import re
from models.exercise import Exercise


class ExerciseMapper:
    def map_exercise(exercise_data):
        match = re.search(r'\(([^)]*)\)', exercise_data['title'])
        type = match.group(1) if match else "Misc"
        exercise = Exercise(
            id=None,
            name=exercise_data['title'],
            type=type,
            object_id=exercise_data['exercise_template_id']
        )
        return exercise