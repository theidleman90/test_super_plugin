import os

from core.errors import (
    PermanentError,
)

from core.plugin_logging import (
    plugin_log,
)


def execute(payload: dict):
    """
    payload example:
{
    "msg": "example",
    "count": 1
}
    """

    # 기본 검증
    if not isinstance(payload, dict):
        raise PermanentError("payload must be dict")

    # TODO: implement logic
    plugin_log(payload, "[test_super_plugin] executed")
    return True
