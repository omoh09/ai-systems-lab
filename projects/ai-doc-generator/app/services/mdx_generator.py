def convert_to_mdx(endpoint, ai_output):
    return f"""
## {endpoint['method']} {endpoint['path']}

### Description
{ai_output['description']}

### Request Example
```json
{ai_output['request_example']}
```
"""