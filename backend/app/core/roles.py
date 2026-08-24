from enum import Enum


class UserRole(str, Enum):
    CITIZEN = "citizen"
    MUNICIPALITY = "municipality"
    CONTRACTOR = "contractor"
    ADMIN = "admin"