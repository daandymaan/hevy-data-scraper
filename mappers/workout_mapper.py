from models.exercise import Exercise
from models.segment import Segment
from models.set import Set
from models.workout import Workout


class WorkoutMapper:
    def map_workout(workout_json_obj, routine_id):
        workout = Workout(
            id = None,
            title=workout_json_obj['title'],
            start_time=workout_json_obj['start_time'],
            updated_at=workout_json_obj['updated_at'],
            end_time=workout_json_obj['end_time'],
            notes=workout_json_obj['description'],
            object_id=workout_json_obj['id'],
            routine_id=routine_id
        )
        workout.segments = workout_json_obj['exercises']
        return workout
    
    def map_segment_for_workout(segment_json_obj, workout_id, exercise_id):
        segment = Segment(
            id = None,
            notes=segment_json_obj['notes'],
            workout_id=workout_id,
            exercise_id=exercise_id
        )
        segment.sets = segment_json_obj['sets']
        return segment
    
    def map_set_for_segment(set_json_obj, segment_id):
        set = Set(
                id=None,
                type=set_json_obj['type'],
                weight=set_json_obj['weight_kg'],
                reps=set_json_obj['reps'],
                duration=set_json_obj['duration_seconds'],
                rpe=set_json_obj['rpe'],
                segment_id=segment_id
        )
        return set

    def map_exercises(self):
        exercises = []
        exercise_ids = set()
        for workout_json in self.json_data:
            for exercise_json in workout_json['exercises']:
                if (exercise_json['exercise_template_id'] not in self.exercise_dict.keys() 
                    and exercise_json['exercise_template_id'] not in exercise_ids):
                    exercise = Exercise(
                        id=None,
                        name=exercise_json['title'],
                        type=None,
                        object_id=exercise_json['exercise_template_id']
                    )
                    exercises.append(exercise)
                    exercise_ids.add(exercise_json['exercise_template_id'])
        return exercises
        