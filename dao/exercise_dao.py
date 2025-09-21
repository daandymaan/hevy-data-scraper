from models.exercise import Exercise
from clients.pgsql_client import PostgreSQLDB


class ExerciseDAO:
    TABLE_NAME = "exercise"
    def __init__(self, pgsql_client: PostgreSQLDB):
        self.pgsql_client = pgsql_client

    def insert_exercise(self, exercise_instance: Exercise):
        data = exercise_instance.get_as_dict()
        return self.pgsql_client.insert_and_return_id(self.TABLE_NAME, data)
    
    def get_all_unique_object_ids(self):
        return self.pgsql_client.get_unique_values(self.TABLE_NAME, "object_id")
    
    def get_all_unique_exercises(self):
        unique_exercises = []
        exercise_records = self.pgsql_client.get_all_unique_records(self.TABLE_NAME, "id")
        for record in exercise_records:
            id, name, type, object_id = record
            exercise = Exercise(id, name, type, object_id)
            unique_exercises.append(exercise)
        return unique_exercises