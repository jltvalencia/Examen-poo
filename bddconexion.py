import psycopg2

class Database:

    def _init_(self):
        self.conn = psycopg2.connect(
            host="localhost",
            database="inventario",
            user="postgres",
            password="12345",
            port=5432
        )

    def execute(self, sql, params=None):
        """
        Ejecuta consultas SQL:
        SELECT, INSERT, UPDATE y DELETE
        """

        cursor = self.conn.cursor()

        cursor.execute(sql, params or ())

        if sql.strip().lower().startswith("select"):
            result = cursor.fetchall()
        else:
            self.conn.commit()
            result = None

        cursor.close()

        return result

    def close(self):
        self.conn.close()