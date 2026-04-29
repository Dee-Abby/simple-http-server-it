import json
from errors import *

def parse_request(raw_bytes):
    if raw_bytes is None:
        raise BadRequestError("Empty request received")
    
    raw_string = raw_bytes.decode("utf-8")

    if "\r\n\r\n" not in raw_string:
        raise BadRequestError("Malformed Request received")
    

    parts = raw_string.split("\r\n\r\n", maxsplit=1)

    header_section = parts[0]
    body_section = parts[1]

# \r\r ------ blank line 

    lines = header_section.split("\r\n")

    if len(lines) < 1:
        raise BadRequestError("No request line found")
    
    request_line = lines[0]
    header_line  = lines[1:]


    parts = request_line.split(" ")
    if len(parts) < 3:
        raise BadRequestError("Invalid Request Line")
    
    method = parts[0].upper() # GET
    url_path = parts[1] # /api/users/123?include=post
    version = parts[2] # HTTP/1.1


    if "?" in url_path:
        main_path, query_string = url_path.split("?", maxsplit=1)
    else:
        main_path = url_path
        query_string = ""


    headers = {}

    for line in header_line:
        if ":" in line:
            key, value  = line.split(":", maxsplit=1)
    headers[key.strip().lower()] = value.strip()


    # query_params = {}


    body = None

    if "content-length" in headers:
        length = int(headers["content-length"])

        if length > 0:
            raw_body = body_section[:length]
            content_type = headers.get("content-type", "")

            if content_type.startswith("application/json"):
                try:
                    body = json.loads(raw_body)
                except json.JsonDecodeError:
                    raise BadRequestError("Invalid JSON format")
            else:
                body = raw_body
    return {
        "method" : method,
        "path"   : url_path,
        "version" : version,
        "headers" : headers,
        "query_params" : query_string,
        "body" : body
    }
