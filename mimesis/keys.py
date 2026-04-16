"""The module **mimesis.keys** provides a set of key functions.

Key functions can be applied to fields and fieldsets using the **key** argument.
These functions are applied after the field's value is generated and before the
field is returned to the caller.
"""

import base64
import hashlib
import re
from collections.abc import Iterable
from typing import Any, Callable

from mimesis.datasets import COMMON_LETTERS, ROMANIZATION_DICT
from mimesis.locales import Locale, validate_locale
from mimesis.random import Random

__all__ = [
    "maybe",
    "romanize",
    "wrap",
    "reverse",
    "slugify",
    "snake_case",
    "camel_case",
    "kebab_case",
    "truncate",
    "remove_whitespace",
    "prefix",
    "suffix",
    "hash_with",
    "base64_encode",
    "urlsafe_base64_encode",
    "redact",
    "join",
    "take_first",
    "take_last",
    "apply_if",
    "pipe",
]


def romanize(locale: Locale) -> Callable[[str], str]:
    """Create a closure function to romanize a given string in the specified locale.

    Supported locales are:

    - Locale.RU (Russian)
    - Locale.UK (Ukrainian)
    - Locale.KK (Kazakh)

    :param locale: Locale.
    :return: A closure that takes a string and returns a romanized string.
    """
    pass


def maybe(value: Any, probability: float = 0.5) -> Callable[[Any, Random], Any]:
    """Return a closure (a key function).

    The returned closure itself returns either **value** or
    the first argument passed to closure with a certain probability (0.5 by default).

    :param value: The value that may be returned.
    :param probability: The probability of returning **value**.
    :return: A closure that takes two arguments.
    """
    pass


def wrap(before: str = "<", after: str = ">") -> Callable[[str], str]:
    """Wrap result with before and after strings.

    Example:
        >>> field('word', key=wrap('[', ']'))
        '[dynamics]'

    :param before: String to prepend.
    :param after: String to append.
    :return: A closure that wraps a string.
    :raises TypeError: If the result is not a string.
    """
    pass


def reverse(value: str) -> str:
    """Reverse the string.

    :param value: Input string to reverse.
    :return: Reversed string.
    :raises TypeError: If result is not a string.

    Example:
        >>> field('word', key=reverse)
        'ebircsed'

    """
    pass


def slugify(value: str) -> str:
    """Convert to URL-friendly slug.

    Example:
        >>> field('sentence', key=slugify)
        'where-are-my-pants'

    :param value: Input string to slugify.
    :return: URL-friendly slug.
    :raises TypeError: If result is not a string.
    """
    pass


def snake_case(value: str) -> str:
    """Convert to snake_case.

    Example:
        >>> field('full_name', key=snake_case)
        'michael_caldwell'

    :param value: Input string to convert.
    :return: snake_case string.
    :raises TypeError: If result is not a string.
    """
    pass


def camel_case(value: str) -> str:
    """Convert to camelCase.

    Example:
        >>> field('sentence', key=camel_case)
        'makeMeASandwich.'

    :param value: Input string to convert.
    :return: camelCase string.
    :raises TypeError: If result is not a string.
    """
    pass


def kebab_case(value: str) -> str:
    """Convert to kebab-case.

    :param value: Input string to convert.
    :return: kebab-case string.
    :raises TypeError: If result is not a string.
    """
    pass


def truncate(max_length: int, suffix: str = "...") -> Callable[[str], str]:
    """Truncate to maximum length.

    Example:
        >>> field('sentence', key=truncate(20))
        'Ports are created...'

    :param max_length: Maximum length of the result.
    :param suffix: Suffix to add when truncating.
    :return: A closure that truncates a string.
    :raises TypeError: If result is not a string.
    :raises ValueError: If max_length is not positive.
    """
    pass


def remove_whitespace(value: str) -> str:
    """Remove all whitespace.

    :param value: Input string.
    :return: String with all whitespace removed.
    :raises TypeError: If result is not a string.
    """
    pass


def prefix(text: str) -> Callable[[str], str]:
    """Add prefix to result.

    Example:
        >>> field('word', key=prefix('user_'))
        'user_order'

    :param text: Prefix text to add.
    :return: A closure that adds a prefix.
    :raises TypeError: If result is not a string.
    """
    pass


def suffix(text: str) -> Callable[[str], str]:
    """Add suffix to result.

    Example:
        >>> field('word', key=suffix('.io'))
        'ecipe.io'

    :param text: Suffix text to add.
    :return: A closure that adds a suffix.
    :raises TypeError: If result is not a string.
    """
    pass


def hash_with(algorithm: str = "sha256") -> Callable[[str], str]:
    """Return a function that hashes a string using the given algorithm.

    Supported algorithms are those available in :mod:`hashlib.algorithms_available`.

    Example:
        >>> field('password', key=hash_with('sha1'))
        'd3e7130d657733468b10c1fd207c4d62b7180cda'

    :param algorithm: Hash algorithm name.
    :return: A closure that hashes a string.
    :raises ValueError: If algorithm is not supported.
    :raises TypeError: If result is not a string.
    """
    pass


def base64_encode(value: str) -> str:
    """Encode as base64.

    :param value: Input string to encode.
    :return: Base64 encoded string.
    :raises TypeError: If result is not a string.

    Example:
        >>> field('word', key=base64_encode)
        'cHJlcGFyZWQ='

    """
    pass


def urlsafe_base64_encode(value: str) -> str:
    """Encode as URL-safe base64.

    :param value: Input string to encode.
    :return: URL-safe base64 encoded string.
    :raises TypeError: If result is not a string.

    Example:
        >>> field('word', key=urlsafe_base64_encode)
        'YXBwZWFscw=='
    """
    pass


def redact(replacement: str = "[REDACTED]") -> Callable[[Any], str]:
    """Replace the entire value with redaction marker.

    Example:
        >>> field('password', key=redact('[CLASSIFIED]'))
        '[CLASSIFIED]'

    :param replacement: Replacement text.
    :return: A closure that returns the replacement text.
    """
    pass


def join(sep: str = ", ") -> Callable[[list[Any]], str]:
    """Join list items with separator.

    Example:
        >>> field('words', quantity=3, key=join(' | '))
        'pci | promise | excel'

    :param sep: Separator string.
    :return: A closure that joins items.
    :raises TypeError: If the result is not iterable.
    """

    def key(v: Iterable[Any]) -> str:
        if not isinstance(v, Iterable):
            raise TypeError(f"join() requires iterable, got {type(v).__name__}")
        return sep.join(str(item) for item in v)

    return key


def apply_if(
    condition: Callable[[Any], bool],
    transform: Callable[[Any], Any],
    otherwise: Callable[[Any], Any] | None = None,
) -> Callable[[Any], Any]:
    """Apply transform only if the condition is true.

    Example:
        >>> field('word', key=apply_if(lambda x: len(x) > 3, str.upper, str.lower))
        'FIELDS'

    :param condition: Condition function.
    :param transform: Transform function to apply if condition is True.
    :param otherwise: Optional transform to apply if condition is False.
    :return: A closure that conditionally transforms the result.
    """
    pass


KeyFunc = Callable[[Any], Any] | Callable[[Any, Random | None], Any]


def pipe(*functions: KeyFunc) -> KeyFunc:
    """Pipe multiple key functions together.

    Example:
        >>> field('full_name', key=pipe(str.lower, slugify, prefix('user-')))
        'user-john-doe'

    :param functions: Key functions to pipe together.
    :return: A closure that applies all functions in sequence.
    """
    pass
