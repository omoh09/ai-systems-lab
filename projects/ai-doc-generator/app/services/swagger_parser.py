def extract_endpoints(swagger: dict):
    endpoints = []

    paths = swagger.get("paths", {})

    for path, methods in paths.items():
        for method, details in methods.items():
            endpoints.append({
                "path": path,
                "method": method.upper(),
                "summary": details.get("summary", ""),
                "request_body": details.get("requestBody", {}),
                "responses": details.get("responses", {})
            })

    return endpoints