class IDGenerator:
    """Base class for generating IDs."""
    _id = 0

    @classmethod
    def get(cls) -> int:
        cls._id += 1
        return cls._id