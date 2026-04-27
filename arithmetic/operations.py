"""사칙연산 순수 함수(부작용 없음, 입출력 없음)."""

from __future__ import annotations

from .exceptions import DivisionByZeroError


def add(a: float, b: float) -> float:
    """두 수의 합을 반환합니다.

    :param a: 첫 번째 피연산자
    :param b: 두 번째 피연산자
    :return: a + b
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """두 수의 차를 반환합니다.

    :param a: 첫 번째 피연산자
    :param b: 두 번째 피연산자
    :return: a - b
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """두 수의 곱을 반환합니다.

    :param a: 첫 번째 피연산자
    :param b: 두 번째 피연산자
    :return: a * b
    """
    return a * b


def divide(a: float, b: float) -> float:
    """몫(실수 나눗셈)을 반환합니다. 나누는 수가 0이면 예외를 던집니다.

    :param a: 피제수(분자)
    :param b: 제수(분모)
    :return: a / b
    :raises DivisionByZeroError: b == 0 인 경우
    """
    if b == 0:
        raise DivisionByZeroError()
    return a / b
