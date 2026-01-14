# grpc_client.py
import os
import grpc

from ../protos import habits_tracker_pb2_grpc as pb2_grpc

_GRPC_ADDR = os.getenv("BACKEND_GRPC_ADDR", "127.0.0.1:50051")

_channel: grpc.aio.Channel | None = None
_stub: pb2_grpc.AppStub | None = None


def get_stub() -> pb2_grpc.AppStub:
    """
    Lazy-init singleton stub.
    Работает с grpc.aio, поэтому методы stuba можно await-ить.
    """
    global _channel, _stub
    if _stub is None:
        _channel = grpc.aio.insecure_channel(_GRPC_ADDR)
        _stub = pb2_grpc.AppStub(_channel)
    return _stub


async def close_channel() -> None:
    global _channel, _stub
    if _channel is not None:
        await _channel.close()
    _channel = None
    _stub = None
