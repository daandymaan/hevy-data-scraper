import psycopg2
from psycopg2.extras import Json

from loggers.hevy_logger import HevyLogger

class PostgreSQLDB:
    def __init__(self, host, database, schema, user, password):
        self.host = host
        self.database = database
        self.schema = schema
        self.user = user
        self.password = password
        self.conn = None
        self.logger = HevyLogger.get_logger()

    def connect(self):
        self.logger.info(f"Connecting to {self.host}/{self.database} as {self.user}")
        try:
            self.conn = psycopg2.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password
            )
            self.conn.set_session(autocommit=False)  # Set autocommit to False
            cur = self.conn.cursor()
            cur.execute(f"SET search_path TO {self.schema}")
            self.logger.info(f"Connected to {self.host}/{self.database} as {self.user}")
            return True
        except psycopg2.Error as e:
            self.logger.error(f"Error connecting to database: {e}")
            return False

    def disconnect(self):
        self.logger.info("Disconnecting from database")
        if self.conn:
            self.conn.close()

    def insert(self, table_name, data):
        """
        Insert data into a table.

        Args:
            table_name (str): Name of the table to insert into.
            data (dict): Dictionary of column names and values to insert.

        Returns:
            bool: True if the insert was successful, False otherwise.
        """
        if not self.conn:
            return False

        columns = ", ".join(data.keys())
        values = ", ".join(["%s"] * len(data))

        query = f"INSERT INTO {table_name} ({columns}) VALUES ({values})"
        try:
            self.logger.info(query)
            cur = self.conn.cursor()
            cur.execute(query, list(data.values()))
            self.conn.commit()
            return True
        except psycopg2.Error as e:
            self.logger.error(f"Error inserting data: {e}")
            return False
        
    def insert_and_return_id(self, table_name, data):
        """
        Insert data into a table and return the ID of the inserted object.

        Args:
            table_name (str): Name of the table to insert into.
            data (dict): Dictionary of column names and values to insert.

        Returns:
            int: ID of the inserted object.
        """
        if not self.conn:
            return None

        columns = ", ".join(data.keys())
        values = ", ".join(["%s"] * len(data))

        query = f"INSERT INTO {table_name} ({columns}) VALUES ({values}) RETURNING id"
        try:
            self.logger.info(query)
            cur = self.conn.cursor()
            cur.execute(query, list(data.values()))
            self.conn.commit()
            return cur.fetchone()[0]
        except psycopg2.Error as e:
            self.logger.error(f"Error inserting data: {e}")
            return None
        
    def insert_json_array(self, table_name, data):
        """
        Insert data into a table with a JSON array column.

        Args:
            table_name (str): Name of the table to insert into.
            data (dict): Dictionary of column names and values to insert.

        Returns:
            bool: True if the insert was successful, False otherwise.
        """
        try :
            cur = self.conn.cursor()

            # Column names
            columns = ", ".join(data.keys())

            # Placeholders (%s for each column)
            placeholders = ", ".join(["%s"] * len(data))

            # Wrap all Python dicts/lists in Json() so psycopg2 sends them as JSON
            values = [
                Json(v) if isinstance(v, (dict, list)) else v
                for v in data.values()
            ]

            query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
            cur.execute(query, values)
            self.conn.commit()
            cur.close()
            return True

        except psycopg2.Error as e:
            self.logger.error(f"Error inserting data: {e}")
            return False

    def update(self, table_name, data, where_clause):
        """
        Update data in a table.

        Args:
            table_name (str): Name of the table to update.
            data (dict): Dictionary of column names and values to update.
            where_clause (str): WHERE clause to filter rows to update.

        Returns:
            bool: True if the update was successful, False otherwise.
        """
        if not self.conn:
            return False

        columns = ", ".join([f"{key} = %s" for key in data.keys()])
        query = f"UPDATE {table_name} SET {columns} WHERE {where_clause}"
        try:
            cur = self.conn.cursor()
            cur.execute(query, list(data.values()))
            self.conn.commit()
            return True
        except psycopg2.Error as e:
            self.logger.error(f"Error updating data: {e}")
            return False

    def delete(self, table_name, where_clause):
        """
        Delete rows from a table.

        Args:
            table_name (str): Name of the table to delete from.
            where_clause (str): WHERE clause to filter rows to delete.

        Returns:
            bool: True if the delete was successful, False otherwise.
        """
        if not self.conn:
            return False

        query = f"DELETE FROM {table_name} WHERE {where_clause}"
        try:
            cur = self.conn.cursor()
            cur.execute(query)
            self.conn.commit()
            return True
        except psycopg2.Error as e:
            self.logger.error(f"Error deleting data: {e}")
            return False

    def get_unique_values(self, table_name: str, field_name: str):
        """
        Retrieves all the unique values for a specified field and table.

        Args:
            table_name (str): The name of the table.
            field_name (str): The name of the field.

        Returns:
            list: A list of unique values.
        """
        if not self.conn:
            return False
        
        query = f"SELECT DISTINCT {field_name} FROM {table_name}"
        try :
            cur = self.conn.cursor()
            cur.execute(query)
            unique_values = [row[0] for row in cur.fetchall()]
            return unique_values
        except psycopg2.Error as e:
            self.logger.error(f"Error getting unique values: {e}")
            return False
        
        
    def get_record_for_value(self, table_name, field_name, value):
        if not self.conn:
            return None

        query = f"SELECT * FROM {table_name} WHERE {field_name} = %s"
        try:
            cur = self.conn.cursor()
            cur.execute(query, (value,))
            record = cur.fetchone()
            return record
        except psycopg2.Error as e:
            self.logger.error(f"Error getting record for value: {e}")
            return None
        
    def get_all_unique_records(self, table_name, field_name):
        if not self.conn:
            return None

        query = f"SELECT DISTINCT ON ({field_name}) * FROM {table_name}"
        try:
            cur = self.conn.cursor()
            cur.execute(query)
            records = cur.fetchall()
            return records
        except psycopg2.Error as e:
            self.logger.error(f"Error getting unique records: {e}")
            return None
        
    def get_last_record(self, table_name):
        if not self.conn:
            return None

        query = f"SELECT * FROM {table_name} ORDER BY id DESC LIMIT 1"
        try:
            cur = self.conn.cursor()
            cur.execute(query)
            record = cur.fetchone()
            return record
        except psycopg2.Error as e:
            self.logger.error(f"Error getting last record: {e}")
            return None