import collections
import collections.abc

_missing = {
    'Mapping': collections.abc.Mapping,
    'MutableMapping': collections.abc.MutableMapping,
    'Sequence': collections.abc.Sequence,
    'MutableSequence': collections.abc.MutableSequence,
    'Set': collections.abc.Set,
    'MutableSet': collections.abc.MutableSet,
    'Iterable': collections.abc.Iterable,
    'Iterator': collections.abc.Iterator,
}

for name, obj in _missing.items():
    if not hasattr(collections, name):
        setattr(collections, name, obj)
