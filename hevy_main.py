from datetime import datetime
import os
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
from clients.hevy_client import HevyClient
from clients.http_client import HttpClient
from dao.exercise_dao import ExerciseDAO
from dao.routine_dao import RoutineDAO
from dao.segment_dao import SegmentDAO
from dao.set_dao import SetDAO
from dao.workout_dao import WorkoutDAO
from loggers.hevy_logger import HevyLogger
from mappers.exercise_mapper import ExerciseMapper
from mappers.routine_mapper import RoutineMapper
from mappers.workout_mapper import WorkoutMapper
from clients.pgsql_client import PostgreSQLDB

def is_data_updated(db_data, json_data):
    dt_utc = datetime.fromisoformat(json_data["updated_at"])
    dt_local = dt_utc.astimezone(ZoneInfo('Europe/London'))
    return db_data.updated_at != dt_local


if __name__ == "__main__":
    logger = HevyLogger.get_logger()
    logger.info("Starting Hevy Automation")
    logger.info("Reading env variables")
    load_dotenv("config/.env")
    PGSQL_CLIENT = PostgreSQLDB(os.environ["PGSQL_HOST"], os.environ["PGSQL_DATABASE"], os.environ["PGSQL_SCHEMA"], os.environ["PGSQL_USER"], os.environ["PGSQL_PASSWORD"])
    PGSQL_CLIENT.connect()

    logger.info("Creating DAOs")
    EXERCISE_DAO = ExerciseDAO(PGSQL_CLIENT)
    ROUTINE_DAO = RoutineDAO(PGSQL_CLIENT)
    WORKOUT_DAO = WorkoutDAO(PGSQL_CLIENT)
    SEGMENT_DAO = SegmentDAO(PGSQL_CLIENT)
    SET_DAO = SetDAO(PGSQL_CLIENT)

    logger.info("Creating clients")
    HTTP_CLIENT = HttpClient(os.environ["BASE_URL"], custom_auth_header_key=os.environ["CUSTOM_AUTH_HEADER_KEY"], custom_auth_header_value=os.environ["CUSTOM_AUTH_HEADER_VALUE"])
    HEVY_CLIENT = HevyClient(HTTP_CLIENT)

    logger.info("Getting unique data from database")
    unique_routines = ROUTINE_DAO.get_all_unique_routines()
    routine_dict = {routine.object_id: routine for routine in unique_routines}
    unique_exercises = EXERCISE_DAO.get_all_unique_exercises()
    exercise_dict = {exercise.object_id: exercise for exercise in unique_exercises}
    unique_workouts = WORKOUT_DAO.get_all_unique_workouts()
    workout_dict = {workout.object_id: workout for workout in unique_workouts}

    last_updated_record = PGSQL_CLIENT.get_last_record("hevy_data")[0].strftime("%Y-%m-%d %H:%M:%S")
    logger.info(f"Last updated: {last_updated_record}")


    logger.info("Getting routine data from Hevy")
    routine_json_data =  HEVY_CLIENT.get_all_routines_from_hevy()

    for routine_json_obj in routine_json_data:
        routine_object_id = routine_json_obj["id"]
        routine = {}
        if routine_object_id not in routine_dict:
            routine = RoutineMapper.map_new_routine(routine_json_obj)
        else:
            existing_routine = routine_dict[routine_object_id]
            if is_data_updated(existing_routine, routine_json_obj):
                routine = RoutineMapper.map_updated_routine(existing_routine.id, routine_json_obj)

        if routine: 
            if routine.id is not None:
                ROUTINE_DAO.update_routine(routine)    
            else:
                routine.id = ROUTINE_DAO.insert_routine(routine)
            routine_dict[routine.object_id] = routine

        for exercise_json_obj in routine_json_obj["exercises"]:
            exercise_object_id = exercise_json_obj["exercise_template_id"]
            if exercise_object_id not in exercise_dict:
                exercise = ExerciseMapper.map_exercise(exercise_json_obj)
                exercise.id = EXERCISE_DAO.insert_exercise(exercise)
                exercise_dict[exercise.object_id] = exercise

    logger.info("Getting workout data from Hevy")
    if last_updated_record is None:
        workouts_json_data = HEVY_CLIENT.get_all_workouts_from_hevy(last_updated_record)
    else: 
        workouts_json_data = HEVY_CLIENT.get_all_workouts_since(last_updated_record)

    logger.info(f"Found {len(workouts_json_data)} new workouts")
    for workout_json_obj in workouts_json_data:
        if "workout" and "type" in workout_json_obj:
            workout_json_obj = workout_json_obj["workout"]
        if workout_json_obj["id"] not in workout_dict:
            logger.info(f"Inserting new workout: {workout_json_obj['id']} {workout_json_obj['start_time']}")
            routine_object_id = workout_json_obj["routine_id"]
            routine = routine_dict[routine_object_id]
            workout = WorkoutMapper.map_workout(workout_json_obj, routine.id)
            workout.id = WORKOUT_DAO.insert_workout(workout)
            for segment_json_obj in workout_json_obj["exercises"]:
                exercise_object_id = segment_json_obj["exercise_template_id"]
                if exercise_object_id not in exercise_dict:
                    logger.info(f"Inserting new exercise: {segment_json_obj['title']}")
                    exercise = ExerciseMapper.map_exercise(segment_json_obj)
                    exercise.id = EXERCISE_DAO.insert_exercise(exercise)
                    exercise_dict[exercise.object_id] = exercise
                exercise_from_dict = exercise_dict[exercise_object_id]
                logger.info(f"Inserting new segment: {segment_json_obj['title']}")
                segment = WorkoutMapper.map_segment_for_workout(segment_json_obj, workout.id, exercise_from_dict.id)
                segment.id = SEGMENT_DAO.insert_segment(segment)
                for set_json_obj in segment_json_obj["sets"]:
                    logger.info(f"Inserting new set: {set_json_obj['weight_kg']} {set_json_obj['reps']}")
                    set = WorkoutMapper.map_set_for_segment(set_json_obj, segment.id)
                    set.id = SET_DAO.insert_set(set)
            workout_dict[workout.object_id] = workout

    data = {
           "workouts_json": workouts_json_data,
           "routines_json": routine_json_data
        }
    result = PGSQL_CLIENT.insert_json_array("hevy_data", data)
    PGSQL_CLIENT.disconnect()

