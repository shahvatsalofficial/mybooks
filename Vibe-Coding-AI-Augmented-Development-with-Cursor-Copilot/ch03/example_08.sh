$ py -c "from vibe_kit.cli_guard import guard_copilot_cli; print(guard_copilot_cli('git branch -D feature-x')); print(guard_copilot_cli('rsync -av --delete --dry-run src/ dst/'))"
(False, 'Destructive flag requires --dry-run or -n first')
(True, 'Approved (6 args): rsync')
