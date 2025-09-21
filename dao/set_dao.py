from models.set import Set
from clients.pgsql_client import PostgreSQLDB


class SetDAO:
    TABLE_NAME = "set"
    def __init__(self, pgsql_client: PostgreSQLDB):
        self.pgsql_client = pgsql_client

    def insert_set(self, set_instance: Set):
        data = set_instance.get_as_dict()
        return self.pgsql_client.insert_and_return_id(self.TABLE_NAME, data)
    
    def get_all_unique_sets(self):
        unique_sets = []
        unique_records = self.pgsql_client.get_all_unique_records(self.TABLE_NAME, "id")
        for record in unique_records:
            id, type, weight, reps, duration, rpe, segment_id = record
            set = Set( id, type, weight, reps, duration, rpe, segment_id)
            unique_sets.append(set)
        return unique_sets