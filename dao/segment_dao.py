from models.segment import Segment
from clients.pgsql_client import PostgreSQLDB


class SegmentDAO:
    TABLE_NAME = "segment"
    def __init__(self, pgsql_client: PostgreSQLDB):
        self.pgsql_client = pgsql_client

    def insert_segment(self, segment_instance: Segment):
        data = segment_instance.get_as_dict()
        return self.pgsql_client.insert_and_return_id(self.TABLE_NAME, data)
    
    def get_all_unique_segments(self):
        unique_segments = []
        unique_records = self.pgsql_client.get_all_unique_records(self.TABLE_NAME, "id")
        for record in unique_records:
            id, notes, workout_id, exercise_id = record
            segment = Segment(id, notes, workout_id, exercise_id)
            unique_segments.append(segment)
        return unique_segments