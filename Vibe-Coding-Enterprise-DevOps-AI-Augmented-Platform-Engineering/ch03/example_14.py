ai_draft_gha = {
    "on": "push",
    "jobs": {
        "build": {
            "env": {"AWS_SECRET_ACCESS_KEY": "${{ secrets.AWS_KEY }}"},
            "steps": [{"uses": "actions/checkout@v4"}],
        },
        "deploy_prod": {
            "permissions": {"id-token": "write"},
            "steps": [{"uses": "aws-actions/configure-aws-credentials@v4"}],
        },
    },
}
