import re
from handlers import *
from errors import *


IDEMPOTENT_ROUTES = {
    ("GET", "/api/users/") : handle_get_users,
    ("POST", "/api/users/") : handle_create_user
}

NON_IDEMPOTENT_ROUTES = [
    (re.compile("/api/users/(?P<user_id>[^/]+)$"), "GET", handle_get_user),
    (re.compile("/api/users/(?P<user_id>[^/]+)$"), "PUT", handle_update_user),
    (re.compile("/api/users/(?P<user_id>[^/]+)$"), "DELETE", handle_delete_user)
]

def router_handler(request):
    method  = request["method"]
    path = request["path"]

    key = (method, path)
    if key in IDEMPOTENT_ROUTES:
        handler  = IDEMPOTENT_ROUTES[key]
        return handler(request)
    
    path_matched_alternate_route = False

    for (pattern, route_method, handler) in NON_IDEMPOTENT_ROUTES:
        match = pattern.fullmatch(path)

        if match is not None:
            if route_method == method:
                path_params = match.groupdict()
                return handler(request, path_params)
            else:
                path_matched_alternate_route = True

        if path_matched_alternate_route:
            raise MethodNotAllowedError("Method not allowed")
        raise NotFoundError("Not Found")