
class ApiException(Exception):
    def __init__(self, status_code: int, message: str, code: int):
        self.status_code = status_code
        self.message = message
        self.code = code


    def to_dict(self):
        return {
            'code': self.code,
            'message': self.message
        }
