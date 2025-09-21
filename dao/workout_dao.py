from models.workout import Workout
from clients.pgsql_client import PostgreSQLDB


class WorkoutDAO:
    TABLE_NAME = "workout"
    def __init__(self, pgsql_client: PostgreSQLDB):
        self.pgsql_client = pgsql_client

    def insert_workout(self, workout_instance: Workout):
        data = workout_instance.get_as_dict()
        print("Data:", data)
        return self.pgsql_client.insert_and_return_id(self.TABLE_NAME, data)
    
    def get_all_unique_workouts(self):
        unique_workouts = []
        workout_records = self.pgsql_client.get_all_unique_records(self.TABLE_NAME, "id")
        for record in workout_records:
            id, title, start_time, updated_at, end_time, notes, object_id, routine_id = record
            workout = Workout(id, title, start_time, updated_at, end_time, notes, object_id, routine_id)
            unique_workouts.append(workout)
        return unique_workouts