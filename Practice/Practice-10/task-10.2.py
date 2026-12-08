def generate_parentheses(n: int) -> list[str]:
    result: list[str] = []

    def backtrack(current: str, open_count: int, close_count: int) -> None:
        if len(current) == 2 * n:
            result.append(current)
            return

        if open_count < n:
            backtrack(current + "(", open_count + 1, close_count)

        if close_count < open_count:
            backtrack(current + ")", open_count, close_count + 1)

    if n > 0:
        backtrack("", 0, 0)
    return result


if __name__ == "__main__":
    assert generate_parentheses(3) == [
        "((()))",
        "(()())",
        "(())()",
        "()(())",
        "()()()",
    ]
    assert generate_parentheses(1) == ["()"]
    assert generate_parentheses(0) == []