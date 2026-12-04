export class EncryptedQueue extends pulumi.ComponentResource {
  public readonly queueArn: pulumi.Output<string>;

  constructor(name: string, args: EncryptedQueueArgs, opts?: pulumi.ComponentResourceOptions) {
    super("org:platform:EncryptedQueue", name, {}, opts);
    const queue = new aws.sqs.Queue(
      `${name}-sqs`,
      {
        kmsMasterKeyId: args.kmsKeyArn,
        tags: { ...args.tags },
      },
      { parent: this }
    );
    this.queueArn = queue.arn;
    this.registerOutputs({ queueArn: this.queueArn });
  }
}
