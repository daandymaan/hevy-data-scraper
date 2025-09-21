from clients.pgsql_client import PostgreSQLDB
from models.routine import Routine


class RoutineDAO:
    TABLE_NAME = "routine"
    def __init__(self, pgsql_client: PostgreSQLDB):
        self.pgsql_client = pgsql_client

    def insert_routine(self, routine_instance: Routine):
        data = routine_instance.get_as_dict()
        return self.pgsql_client.insert_and_return_id(self.TABLE_NAME, data)
    
    def update_routine(self, routine_instance: Routine):
        data = routine_instance.get_as_dict()
        where_clause = f"id = {routine_instance.id}"
        return self.pgsql_client.update(self.TABLE_NAME, data, where_clause)
    
    def get_all_unique_object_ids(self):
        return self.pgsql_client.get_unique_values(self.TABLE_NAME, "object_id")
    
    def get_all_unique_routines(self):
        unique_routines = []
        routine_records = self.pgsql_client.get_all_unique_records(self.TABLE_NAME, "id")
        for record in routine_records:
            routine_id, object_id, title, created_at, updated_at = record
            routine = Routine(routine_id, object_id, title, created_at, updated_at)
            unique_routines.append(routine)
        return unique_routines