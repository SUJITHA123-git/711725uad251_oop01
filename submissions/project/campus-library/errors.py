class LibraryError(Exception):
    """Anything that goes wrong in the library."""
    pass


class NotAvailableError(LibraryError):
    pass


class LimitReachedError(LibraryError):
    pass