import inspect
import sys
from types import FrameType
from typing import Any, Never, Optional, TypeAliasType, overload

import typeguard

type Type[T] = type[T] | tuple[type[T]]
type AnyType[T] = Type[T] | TypeAliasType


class _ErrorSentinel:
    pass


class _NoValueSentinel:
    pass


ERROR: _ErrorSentinel = _ErrorSentinel()
NOVALUE: _NoValueSentinel = _NoValueSentinel()


def error(*args: Any, **kwargs: Any) -> Never:
    """Passes all arguments to print() printing to stderr and exits with code 1"""
    print(*args, file=sys.stderr, **kwargs)
    exit(1)


def unreachable() -> Never:
    currentframe: Optional[FrameType] = inspect.currentframe()

    if currentframe is None:
        error(f"FATAL: Could not get current frame to show unreachable code location!")

    frame: Optional[FrameType] = currentframe.f_back

    if frame is None:
        error(f"FATAL: Could not get previous frame to show unreachable code location!")

    filename: str = frame.f_code.co_filename
    lineno: int | Any = frame.f_lineno
    error(f"FATAL: Entered unreachable code in {filename}:{lineno}")


def check_type(v: Any, t: AnyType) -> bool:
    try:
        typeguard.check_type(v, t)
        return True
    except Exception:
        return False


@overload
def cget[T](
    d: dict[str, T], key: str, /, *, default: _NoValueSentinel
) -> T | _NoValueSentinel: ...
@overload
def cget[T](d: dict[str, T], key: str, /, *, default: _ErrorSentinel) -> T | Never: ...
@overload
def cget[T](d: dict[str, T], key: str, /, *, default: T) -> T: ...
@overload
def cget[T](d: dict[str, T], key: str, /) -> T | _NoValueSentinel: ...


@overload
def cget[T](
    l: list[T], idx: int, /, *, default: _NoValueSentinel
) -> T | _NoValueSentinel: ...
@overload
def cget[T](l: list[T], idx: int, /, *, default: _ErrorSentinel) -> T | Never: ...
@overload
def cget[T](l: list[T], idx: int, /, *, default: T) -> T: ...
@overload
def cget[T](l: list[T], idx: int, /) -> T | _NoValueSentinel: ...


def cget[T](
    c: dict[str, T] | list[T],
    /,
    k: str | int,
    *,
    default: T | _ErrorSentinel | _NoValueSentinel = NOVALUE,
) -> T | _NoValueSentinel:
    """Gets the value for key from the dictionary d and defaults to `default` if given or None."""
    value: T | _ErrorSentinel | _NoValueSentinel
    if isinstance(c, dict) and isinstance(k, str):
        value = c.get(k, default)
    elif isinstance(c, list) and isinstance(k, int):
        try:
            value = c[k]
        except IndexError:
            value = default
    else:
        unreachable()

    if isinstance(value, _ErrorSentinel):
        error(f"Error: Missing required key '{k}'")

    return value


@overload
def cgettyped[T, U](
    d: dict[str, T], key: str, /, expected: Type[U]
) -> U | _NoValueSentinel: ...
@overload
def cgettyped[T](
    d: dict[str, T], key: str, /, expected: TypeAliasType
) -> T | _NoValueSentinel: ...
@overload
def cgettyped[T, U](
    l: list[T], idx: str, /, expected: Type[U]
) -> U | _NoValueSentinel: ...
@overload
def cgettyped[T](
    l: list[T], idx: str, /, expected: TypeAliasType
) -> T | _NoValueSentinel: ...


def cgettyped[T, U](
    c: dict[str, T] | list[T],
    k: str | int,
    expected: AnyType[U],
) -> U | _NoValueSentinel:
    value: T | _NoValueSentinel = cget(c, k)  # type: ignore

    if check_type(value, expected):
        val: U = value  # type: ignore
        return val
    return NOVALUE


@overload
def cexpect[T](d: dict[str, T], key: str, /, expected: T) -> T: ...
@overload
def cexpect[T](l: list[T], idx: int, /, expected: T) -> T: ...


def cexpect[T](d: dict[str, T] | list[T], key: str | int, /, expected: T) -> T:
    value: T = cget(d, key, default=ERROR)  # type: ignore

    if value != expected:
        error(f"Error: Expected '{key}' to be '{expected}', but got '{value}'")

    return value


@overload
def cexpecttyped[T, U](
    d: dict[str, T], key: str, /, expected: Type[U]
) -> U | Never: ...
@overload
def cexpecttyped[T](
    d: dict[str, T], key: str, /, expected: TypeAliasType
) -> T | Never: ...
@overload
def cexpecttyped[T, U](l: list[T], idx: int, /, expected: Type[U]) -> U | Never: ...
@overload
def cexpecttyped[T](l: list[T], idx: int, /, expected: TypeAliasType) -> T | Never: ...


def cexpecttyped[T, U](
    c: dict[str, T] | list[T],
    k: str | int,
    /,
    expected: AnyType[U],
) -> T | U | Never:
    value: T = cget(c, k, default=ERROR)  # type: ignore

    if not check_type(value, expected):
        error(f"Error: Expected '{k}' to be '{expected}', but got '{type(value)}'")

    return value
