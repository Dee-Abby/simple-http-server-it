import json

STATUS_PHRASES = {
    200 : "OK",
    201 : "Created",
    204 : "No Content",
    400 : "Bad Request",
    404 : "Not Found",
    405 : "Method Not Allowed",
    500 : "Internal Server Error",
}


def build_response(status_code, extra_headers, body):
    phrase = STATUS_PHRASES.get(status_code)

    if body is None:
        body_string = ""
    elif body is dict() or list():
        body_string = json.dumps(body)
    else:
        body_string = str(body)
    


    headers = {}

    if body is dict() or list():
        headers["Content-Type"] = "application/json"
    else:
        headers["Content-Type"] = "text/plain"
    
    headers["Content-Length"] = len(body_string.encode("utf-8"))

    for key, value in extra_headers.items():
        headers[key] = value


    status_line = "HTTP/1.1 " + str(status_code) + " " + phrase
    

    header_line = []

    for key, value in headers.items():
        header_line.append(str(key) + ": " + str(value))

    headers_block = "\r\n".join(header_line)

    response_string = status_line + "\r\n" + headers_block + "\r\n" + "\r\n" + body_string


    return response_string.encode("utf-8")