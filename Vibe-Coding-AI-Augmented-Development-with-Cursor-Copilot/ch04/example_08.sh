$ py -c "from vibe_kit.constraint_checker import validate_generated_ast; print(validate_generated_ast('import requests as req\nimport yaml as y\ny.load(\"{}\")\nModel.parse_obj({})'))"
['Banned import: requests', 'Banned call: yaml.load()', 'Deprecated Pydantic v1 call: .parse_obj()']
