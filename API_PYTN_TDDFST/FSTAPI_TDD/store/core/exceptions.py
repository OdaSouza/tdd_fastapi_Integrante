class baseException(Exception):
    message: str = "Internal Server Error"
    def __init__(self, message: str | None = None) -> None:
        if message is not None:
            self.message = message
        super().__init__(self.message)

class NotFoundException(baseException):
     message: str = "Produto desencontrado."