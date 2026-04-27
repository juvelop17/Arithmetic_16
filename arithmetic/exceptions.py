"""도메인 계산 관련 예외."""


class DivisionByZeroError(ValueError):
    """나눗셈에서 나누는 수가 0일 때 발생합니다."""

    def __init__(self, message: str = "0으로 나눌 수 없습니다.") -> None:
        super().__init__(message)
