from azure.ai.ml import MLClient, automl, Input
from azure.ai.ml.constants import AssetTypes
from azure.identity import DefaultAzureCredential

ml_client = MLClient(DefaultAzureCredential(), "<SUB_ID>", "rg-finsight-ai", "mlw-finsight-prod")
job = automl.classification(
    compute="cpu-cluster-ds3",
    experiment_name="finsight-loan-default",
    training_data=Input(type=AssetTypes.MLTABLE, path="azureml:loan-data:1"),
    target_column_name="is_default",
    primary_metric="AUC_weighted",
    n_cross_validations=5,
)
job.set_limits(timeout_minutes=30, max_trials=12, enable_early_termination=True)
returned_job = ml_client.jobs.create_or_update(job)
print(f"Submitted AutoML job: {returned_job.name} | Status: {returned_job.status}")
