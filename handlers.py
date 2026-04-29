from response import build_response


USERS = {
    "1": {"id": "1", "name": "Habeebullah"},
    "2": {"id": "2", "name": "Ahmad"},
}



def handle_get_users(request):
    all_users = list(USERS.values())
    return build_response(200, {}, all_users)

def handle_create_user(request):
    if request['body'] is None:
        return build_response(400, {}, {"error": "No message found"})
    return build_response(201, {}, {"created" : "True"})

def handle_get_user(request, path):
    user_id = path["user_id"]
    return build_response(201, {}, {"user_id" : user_id})

def handle_delete_user(request, path):
    return build_response(204, {}, {"message" : "No content"})

def handle_update_user(request, path):
    user_id = path['user_id']
    user = USERS.get(user_id)

    if user is None:
        return build_response(404, {}, {"error" : "User not found"})
    
    if request["body"] is None:
        return build_response(404, {}, {"error" : "Body Required"})
    
    name = request['body'].get("name")
    updated_user = {
        "id" : user_id,
        "name" : name
    }

    USERS[user_id] = updated_user
    return build_response(200, {}, updated_user)