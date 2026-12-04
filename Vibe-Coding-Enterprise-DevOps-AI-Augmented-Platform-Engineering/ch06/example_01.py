import shlex

READ_ONLY_VERBS = {
    "kubectl": {"get", "describe", "logs", "top", "events"},
    "helm": {"list", "status", "history", "get"},
}
UNSAFE_TOKENS = {"&&", "||", ";", "|", ">", ">>", "--force"}
