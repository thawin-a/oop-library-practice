class Book:
    def __init__(self, id, status):
        self._id = id
        self._status = status

    def IsAvailable(self):
        if self._status == "True":
            return True
        else:
            return False