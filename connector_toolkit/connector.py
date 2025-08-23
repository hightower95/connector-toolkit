
class Connector:
    def __init__(self, part_number: str):
        self.part_number = part_number

    def get_part_code(self, minified=False, **kwargs):
        if minified:
            return self.minified_part_code
        return self.part_code

    @property
    def part_code(self):
        pass

    @property
    def minified_part_code(self):
        pass

    @classmethod
    def from_dict(cls, part_number: str, *args, **data):
        instance = cls(part_number)
        for key, value in data.items():
            setattr(instance, key, value)
        return instance
    
    def __repr__(self):
        return f"Connector(part_number={self.part_number})"
