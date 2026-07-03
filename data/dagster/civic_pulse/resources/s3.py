from dagster import ConfigurableResource
import boto3


class S3Resource(ConfigurableResource):
    bucket: str = "civicpulse-uploads"
    region: str = "us-east-1"

    def client(self):
        return boto3.client("s3", region_name=self.region)

    def list_files(self, prefix: str = "") -> list[str]:
        resp = self.client().list_objects_v2(Bucket=self.bucket, Prefix=prefix)
        return [obj["Key"] for obj in resp.get("Contents", [])]


s3_resource = S3Resource()
