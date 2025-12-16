class DuplicateError(Exception):
    """Raised when unique constraints are violated."""

    status_code = 409

    def __init__(self, message="username or email already exists"):
        super().__init__(message)

    def payload(self):
        return {"message": str(self)}

