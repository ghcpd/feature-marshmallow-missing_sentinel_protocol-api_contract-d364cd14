import typing

EXCLUDE: typing.Final = "exclude"
INCLUDE: typing.Final = "include"
RAISE: typing.Final = "raise"


class _Missing:
    """Sentinel object used to indicate missing values in marshmallow fields.

    Follows the Python sentinel pattern (like ``None``, ``Ellipsis``,
    ``NotImplemented``) with proper equality, hashing, and pickling support.
    """

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __bool__(self):
        return False

    def __copy__(self):
        return self

    def __deepcopy__(self, _):
        return self

    def __eq__(self, other):
        return isinstance(other, _Missing)

    def __hash__(self):
        return hash(("marshmallow", "missing"))

    def __repr__(self):
        return "missing"

    def __str__(self):
        return ""

    def __format__(self, format_spec):
        if format_spec:
            return format("", format_spec)
        return ""

    def __reduce__(self):
        return (_Missing, ())


def is_missing(value: typing.Any) -> bool:
    """Check whether a value is the ``missing`` sentinel.

    This is the preferred way to test for missing values, as it supports
    both identity and equality checks consistently.

    :param value: The value to check.
    :return: ``True`` if the value is the missing sentinel.
    """
    return value is missing or isinstance(value, _Missing)


missing: typing.Final = _Missing()
