"""Сұрақтар банкі мен шпаргалка деректерін біріктіру модулі."""

from .cheatsheet import CHEATSHEET
from .java_1_2 import QUESTIONS as JAVA_1_2
from .java_3_4_5 import QUESTIONS as JAVA_3_4_5
from .java_6_7_8 import QUESTIONS as JAVA_6_7_8
from .java_9_10_11 import QUESTIONS as JAVA_9_10_11
from .docker_2_3 import QUESTIONS as DOCKER_2_3
from .docker_4_5 import QUESTIONS as DOCKER_4_5
from .docker_6_7_8 import QUESTIONS as DOCKER_6_7_8
from .docker_9_10 import QUESTIONS as DOCKER_9_10


def get_all_questions() -> list[dict]:
    return (
        JAVA_1_2
        + JAVA_3_4_5
        + DOCKER_2_3
        + DOCKER_4_5
        + JAVA_6_7_8
        + JAVA_9_10_11
        + DOCKER_6_7_8
        + DOCKER_9_10
    )


def get_cheatsheet() -> list[dict]:
    return CHEATSHEET

