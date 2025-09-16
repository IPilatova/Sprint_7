def log_response(response):
    try:
        json_data = response.json()
    except ValueError:
        json_data = None

    request_body = response.request.body
    if request_body:
        try:
            request_body = request_body.decode('utf-8')
        except AttributeError:
            pass

    log = f"""
    REQUEST:
        URL: {response.request.url}
        METHOD: {response.request.method}
    """

    if response.request.method.upper() == 'POST' and request_body:
        log += f"    JSON: {request_body}\n"

    log += f"""
    RESPONSE:
        STATUS_CODE: {response.status_code}
        CONTENT: {response.content}
        JSON: {json_data}
        TEXT: {response.text}
    """
    print(log)