from datetime import datetime
import re
from zoneinfo import ZoneInfo
from models.exercise import Exercise
from models.routine import Routine


class RoutineMapper:
    def map_new_routine(routine_json_data):
        routine = Routine(
            id=None,
            object_id=routine_json_data['id'],
            title=routine_json_data['title'],
            created_at=routine_json_data['created_at'],
            updated_at=routine_json_data['updated_at']
        )
        routine.exercises = routine_json_data['exercises']
        return routine
    
    def map_updated_routine(routine_id, routine_json_data):
        routine = Routine(
            id=routine_id,
            object_id=routine_json_data['id'],
            title=routine_json_data['title'],
            created_at=routine_json_data['created_at'],
            updated_at=routine_json_data['updated_at']
        )
        routine.exercises = routine_json_data['exercises']
        return routine

    