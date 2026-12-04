import * as aws from "@pulumi/aws";
import * as pulumi from "@pulumi/pulumi";

export function createArchiveBucket(name: string, kmsKeyArn: pulumi.Input<string>) {
  return new aws.s3.BucketV2(
    name,
    { bucket: `org-prod-${name}`, forceDestroy: false },
    {
      protect: true,
      aliases: [{ name: "legacy-archive-bucket" }],
    }
  );
}
