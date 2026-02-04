from minio import Minio
from minio.error import S3Error

client = Minio(
    "d42edgeai:9090",
    access_key="jetson-reid",
    secret_key="labaparole",
    secure=False  # IMPORTANT: no https
)

bucket = "jetson-reid"

# Create bucket if missing
if not client.bucket_exists(bucket):
    client.make_bucket(bucket)

# Upload a test file
client.fput_object(
    bucket_name=bucket,
    object_name="/etc/hello_sent.txt",
    file_path="test/hello.txt"
)

print("Upload OK")
