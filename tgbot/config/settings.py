import os
class Settings:

    DB_HOST = "localhost"
    DB_NAME = "barbersmap"
    DB_USER = "root"
    DB_PASS = "root"
    DB_AUTH_PLUGIN = "mysql_native_password"


    BOT_TOKEN = ""

    @staticmethod
    def db_config():
        return {
            "host": Settings.DB_HOST,
            "database": Settings.DB_NAME,
            "user": Settings.DB_USER,
            "password": Settings.DB_PASS,
	    "auth_plugin": Settings.DB_AUTH_PLUGIN
        }
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))