
class Connector:
    def __init__(self, part_number: str):
        self._part_number = part_number
        self._specification = None

    def get_part_code(self, minified=False, **kwargs):

        if not self.specification:
            raise ValueError("Specification is not set for this connector.")
        else:
            return self.specification.generate_part_code(self)
    
    @property
    def part_number(self):
        return self._part_number

    @property
    def specification(self):
        return self._specification

    @property
    def part_code(self):
        return self.get_part_code(minified=False)

    @property
    def minified_part_code(self):
        return self.get_part_code(minified=True)

    @classmethod
    def from_dict(cls, part_number: str, *args, **data):
        instance = cls(part_number)
        for key, value in data.items():
            if hasattr(instance, key):
                setattr(instance, key, value)
            else:
                print(f"Warning: Unknown attribute {key} for {cls.__name__}")
                # TODO - log warning
                setattr(instance, key, value)
        return instance
    
    def __repr__(self):
        return f"Connector(part_number={self.part_number})"
