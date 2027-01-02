"""Choose the next Fluxzero chart version from the two upstream release lines."""

import json
import re
import sys


def version(value):
    if not re.fullmatch(r'(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)', value):
        raise ValueError(f'Expected a stable version, got {value!r}')
    return tuple(map(int, value.split('.')))


def operator_version(value):
    base, _, build = value.partition('-fz.')
    if build and not re.fullmatch(r'\d+\.\d+', build):
        raise ValueError(f'Invalid operator build {value!r}')
    return version(base) + tuple(map(int, build.split('.')) if build else ())


def next_chart(chart, upstream, operator):
    current = chart['version']
    app = chart['appVersion']
    # Before the first stable release the version included the upstream base.
    legacy = re.fullmatch(r'(.+)-fz\.\d+', current)
    base = legacy[1] if legacy else chart['annotations']['fluxzero.io/upstream-chart-version']
    old_base, new_base = version(base), version(upstream)
    old_operator, new_operator = operator_version(app), operator_version(operator)
    if new_base < old_base or new_operator < old_operator:
        raise ValueError('Refusing to downgrade the upstream chart or operator')
    if new_base == old_base and operator == app:
        return None
    if legacy:
        return '1.0.0'

    major, minor, patch = version(current)
    if new_base[0] != old_base[0] or new_operator[0] != old_operator[0]:
        return f'{major + 1}.0.0'
    if new_base[1] != old_base[1] or new_operator[1] != old_operator[1]:
        return f'{major}.{minor + 1}.0'
    return f'{major}.{minor}.{patch + 1}'


if __name__ == '__main__':
    print(next_chart(json.load(sys.stdin), *sys.argv[1:]) or '')
