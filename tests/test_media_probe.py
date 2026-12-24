import asyncio

import httpx
import pytest

from mb_audit.audit.media import _probe


def _size(handler) -> int | None:
    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            return await _probe(client, "https://example.com/a.jpg")

    return asyncio.run(run()).size


def test_head_reports_the_file_size():
    assert _size(lambda request: httpx.Response(200, headers={"content-length": "5000"})) == 5000


@pytest.mark.parametrize(
    "content_range,size", [("bytes 0-0/5000", 5000), ("bytes 0-0/*", None), (None, None)]
)
def test_the_ranged_fallback_reports_the_whole_file_not_the_one_byte(content_range, size):
    def handler(request):
        if request.method == "HEAD":
            return httpx.Response(405)
        headers = {"content-range": content_range} if content_range else {}
        return httpx.Response(206, content=b"x", headers=headers)

    assert _size(handler) == size
