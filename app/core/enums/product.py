from enum import Enum

class ProductType(str, Enum):
    RM = "RM"        # Raw Material
    SFG = "SFG"      # Semi Finished Good
    FG = "FG"        # Finished Good
    SERVICE = "SERVICE"