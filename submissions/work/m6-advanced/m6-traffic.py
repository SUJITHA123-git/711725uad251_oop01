from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    def next(self):
        if self == Light.RED:
            return Light.GREEN
        elif self == Light.GREEN:
            return Light.AMBER
        else:
            return Light.RED

    @property
    def seconds(self):
        if self == Light.RED:
            return 30
        elif self == Light.GREEN:
            return 25
        else:
            return 5


light = Light.RED

for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()