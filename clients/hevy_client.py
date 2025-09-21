import math
from clients.http_client import HttpClient


class HevyClient:
    def __init__(self, httpClient: HttpClient):
        self.HTTP_CLIENT = httpClient

    def get_workout_count(self):
        endpoint = "/v1/workouts/count"
        response = self.HTTP_CLIENT.get(endpoint)
        return response["workout_count"]

    def get_workouts(self, page,):
        endpoint = "/v1/workouts/events"
        response = self.HTTP_CLIENT.get(endpoint, {"page": page, "pageSize": 10})
        return response

    def get_all_workouts_from_hevy(self):
        workout_count = self.get_workout_count()
        page_size = 10
        workouts = []
        for page in range(1, math.ceil(workout_count / page_size) + 1):
            results = self.get_workouts(page)
            workouts.extend(results["workouts"])
        return workouts
    
    def get_all_workouts_since(self, last_updated):
        endpoint = "/v1/workouts/events"
        response = self.HTTP_CLIENT.get(endpoint, {"since": last_updated})
        if response["events"] is None:
            return []
        return response["events"]

    def get_all_routines_from_hevy(self):
        endpoint = "/v1/routines"
        response = self.HTTP_CLIENT.get(endpoint)
        return response["routines"]
