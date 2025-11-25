from minio import Minio
from airflow.hooks.base import BaseHook # type: ignore

def get_minio_client():
    minio = BaseHook.get_connection('minio')
    client = Minio(
        # endpoint=minio['endpoint_url'].split('//')[1],
        endpoint=minio.extra_dejson['endpoint_url'].split('//')[1],
        # access_key=minio['aws_access_key_id'],
        access_key=minio.login,
        # secret_key=minio['aws_secret_access_key'],
        secret_key=minio.password,
        secure=False
    )
    return client