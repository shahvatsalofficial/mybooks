sample_changes = [
    {"type": "aws_rds_cluster", "address": "aws_rds_cluster.old", "change": {"actions": ["delete"]}},
    {"type": "aws_rds_cluster", "address": "module.db.aws_rds_cluster.new", "change": {"actions": ["create"]}},
]
warnings = detect_accidental_renames(sample_changes)
assert len(warnings) == 1
print(warnings[0])
