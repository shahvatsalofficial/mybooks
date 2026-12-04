import * as pulumi from "@pulumi/pulumi";
import * as aws from "@pulumi/aws";

export interface GovernanceTags {
  Owner: string;
  Environment: "dev" | "staging" | "prod";
  CostCenter: string;
}

export interface EncryptedQueueArgs {
  kmsKeyArn: pulumi.Input<string>;
  tags: GovernanceTags;
}
