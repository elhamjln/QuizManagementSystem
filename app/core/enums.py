from enum import Enum


class RoleType(str, Enum):
    ADMIN = "ADMIN"
    DESIGNER = "DESIGNER"
    JUDGE = "JUDGE"
    PLAYER = "PLAYER"


class QuestionType(str, Enum):
    MCQ = "MCQ"
    DESCRIPTIVE = "DESCRIPTIVE"


class SubmissionStatus(str, Enum):
    PENDING = "PENDING"
    AUTO_GRADED = "AUTO_GRADED"
    WAITING_JUDGE = "WAITING_JUDGE"
    JUDGED = "JUDGED"


class ContestStatus(str, Enum):
    DRAFT = "DRAFT"
    REGISTERING = "REGISTERING"
    RUNNING = "RUNNING"
    FINISHED = "FINISHED"