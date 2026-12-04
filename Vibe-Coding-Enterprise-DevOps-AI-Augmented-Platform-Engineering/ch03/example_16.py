def run_ci_audit(gha: dict, gl: dict) -> dict[str, list[str]]:
    gha_errs = (
        lint_github_workflow(gha)
        + lint_oidc_isolation(gha)
        + validate_matrix_and_envs(gha)
    )
    gl_errs = validate_gitlab_dag(gl)
    return {"github": gha_errs, "gitlab": gl_errs}
