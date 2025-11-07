import dotenv
import os
from datetime import timedelta
dotenv.load_dotenv()
class Setting():
    DATABASE_URL = os.getenv('DATABASE_URL')
    MINIO_ENDPOINT = "minio.0nline.tech"#"192.168.10.108:9000"
    MINIO_ACCESS_KEY = "LYZO0yrBND4tj8G0bQj3"#"lN4WC1vRmGFUbSxYiQQK"
    MINIO_SECRET_KEY = "mjYXT8UDbEnrqQH5pmWZQ7trEq2Pi9g6bqPi6GJ3"#"sUc4bldZ5IzjxzYZSnM56r5oUl1ta8Q5CvVhBWl9"


    # MINIO_ENDPOINT = "192.168.10.108:9000"
    # MINIO_ACCESS_KEY = "lN4WC1vRmGFUbSxYiQQK"
    # MINIO_SECRET_KEY = "sUc4bldZ5IzjxzYZSnM56r5oUl1ta8Q5CvVhBWl9"

    MINIO_BUCKET_NAME = "7xi"
    minio_valid_time = timedelta(hours=1)
    MINIO_USER_DEFAULT_AVATAR = "avatar/SDUlogo.png"
setting = Setting()