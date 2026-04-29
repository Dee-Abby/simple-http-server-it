class BadRequestError(Exception):
    pass
    # def __init__(self, message):
    #     self.message = message
    #     self.status_code = 400
    #     Exception.__init__(message) 

class NotFoundError(Exception):
    pass

class MethodNotAllowedError(Exception):
    pass 
