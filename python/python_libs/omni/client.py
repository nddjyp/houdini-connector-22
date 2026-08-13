# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
#
# Omniverse Houdini Connector - Python 3.13 compatibility shim.
#
# Houdini 22.0.368 ships Python 3.13, but the NVIDIA prebuilt omni Python
# bindings (omni.client, omni.log, omni.core, omni.str, ...) are only built for
# cp39..cp312.  They cannot be imported under Python 3.13.
#
# The C++ bindings (homni.client - HoudiniOmniPy) ARE built for Python 3.13 and
# expose the same core Omniverse client functionality through the C API
# (omniclient.dll).  This module provides a pure-Python compatibility layer on
# top of homni.client so that the rest of the connector's python code
# (homni.utils, homni.logging, pythonrc.py, ...) can still be imported and
# used for reading from Nucleus.
#
# This is a minimal shim: it implements the omni.client API surface actually
# used by the connector.  Features that have no homni.client equivalent
# (checkpoints, server info, authentication callbacks) are stubbed out and will
# raise a clear NotImplementedError if exercised.

import enum

from homni import client as _hclient


class Result(enum.IntEnum):
    """Maps to omni.client.Result values."""
    OK = 0
    ERROR = 1
    SERVER_NOT_FOUND = 2
    SERVER_DISCONNECTED = 3
    CONNECTION_CANCELED = 4
    JOB_NOT_FINISHED = 5
    NOT_PERMITTED = 6
    NOT_FOUND = 7
    ALREADY_EXISTS = 8
    INVALID_ARGUMENT = 9
    INVALID_PATH = 10
    INVALID_URL = 11
    INVALID_PARAMETER = 12
    INVALID_TYPE = 13
    INVALID_OPERATION = 14
    IMPLEMENTATION_ERROR = 15
    AUTHORIZATION_ERROR = 16
    SERVER_ERROR = 17
    FAILURE = 18
    STOP = 19
    UNKNOWN = 20


class CopyBehavior(enum.IntEnum):
    """Maps to omni.client.CopyBehavior values."""
    ERROR = 0
    OVERWRITE = 1
    UPDATE = 2
    REMOVE = 3


class PathType(enum.IntEnum):
    """Maps to omni.client.PathType values."""
    OTHER = 0
    FILE = 1
    DIRECTORY = 2
    SYMLINK = 3


class _Url:
    """Minimal stand-in for the object returned by omni.client.break_url()."""

    def __init__(self, path="", host="", user="", port="", scheme=""):
        self.path = path or ""
        self.host = host or ""
        self.user = user or ""
        self.port = port or ""
        self.scheme = scheme or ""
        self.userInfo = "%s:%s" % (user, port) if user else ""

    @property
    def query(self):
        return None

    @query.setter
    def query(self, value):
        pass

    def __repr__(self):
        return "<_Url path=%r host=%r>" % (self.path, self.host)


def break_url(url):
    """Break an Omniverse URL into its components.

    Returns an object with .scheme, .host, .user, .port, .path, .query.
    Implemented via homni.client.parseOmniPath().
    """
    if not url:
        return _Url()

    try:
        parsed = _hclient.parseOmniPath(url)
        components = parsed
        if hasattr(parsed, "path"):
            return _Url(
                path=parsed.path or "",
                host=parsed.host or "",
                user=parsed.user or "",
                port=parsed.port or "",
            )
    except Exception:
        pass

    # Fallback: crude manual parse for omniverse://host/path
    scheme = ""
    rest = url
    if "://" in url:
        scheme, rest = url.split("://", 1)

    host = ""
    path = ""
    if "/" in rest:
        host, path = rest.split("/", 1)
        path = "/" + path
    else:
        host = rest

    return _Url(path=path, host=host, scheme=scheme)


def stat(url):
    """Return (Result, PathInfo) for the given URL.

    Implemented via homni.client.stat().  Returns (Result.OK, info) on success
    or (Result.NOT_FOUND, None) if the path does not exist.
    """
    try:
        info = _hclient.stat(url)
        if info is None:
            return Result.NOT_FOUND, None
        return Result.OK, _PathInfo(info)
    except Exception:
        return Result.ERROR, None


class _PathInfo:
    """Minimal PathInfo wrapper around homni.client.PathInfo."""

    def __init__(self, info):
        self._info = info
        self.modifiedTimeStampNs = getattr(info, "modifiedTimeStampNs", 0)
        self.createdTimeStampNs = getattr(info, "createdTimeStampNs", 0)
        self.size = getattr(info, "size", 0)


def list(url):
    """Return (Result, list) of entries in the given directory.

    Implemented via homni.client.list().  Returns (Result.OK, [str]) on success.
    """
    try:
        entries = _hclient.list(url)
        return Result.OK, list(entries)
    except Exception:
        return Result.ERROR, []


def copy(src, dst, behavior=CopyBehavior.ERROR):
    """Copy src to dst.

    Implemented via homni.client.copy().  behavior OVERWRITE maps to
    overWrite=True.
    """
    try:
        over_write = behavior == CopyBehavior.OVERWRITE
        ok = _hclient.copy(src, dst, over_write)
        return Result.OK if ok else Result.ERROR
    except Exception:
        return Result.ERROR


def create_folder(url):
    """Create a folder on the server.

    homni.client does not expose createFolder, so this is not supported.
    """
    raise NotImplementedError(
        "omni.client.create_folder is not available in the Python 3.13 shim. "
        "Use homni.client download/upload instead."
    )


def get_server_info(url):
    """Return (Result, ServerInfo).

    Not supported by the Python 3.13 shim.
    """
    raise NotImplementedError(
        "omni.client.get_server_info is not available in the Python 3.13 shim."
    )


async def get_server_info_async(url):
    """Async version of get_server_info. Not supported."""
    raise NotImplementedError(
        "omni.client.get_server_info_async is not available in the Python 3.13 shim."
    )


def list_checkpoints(_url):
    """Return (Result, list) of checkpoints. Not supported."""
    raise NotImplementedError(
        "omni.client.list_checkpoints is not available in the Python 3.13 shim."
    )


async def list_checkpoints_async(_url):
    """Async version of list_checkpoints. Not supported."""
    raise NotImplementedError(
        "omni.client.list_checkpoints_async is not available in the Python 3.13 shim."
    )


def set_authentication_message_box_callback(_callback):
    """Authentication callback registration.

    Not supported in the Python 3.13 shim - no-op.
    """


def authentication_cancel(_handle):
    """Cancel an authentication request. Not supported - no-op."""


def get_version():
    """Return the omni.client version string (from homni.client)."""
    try:
        return _hclient.getVersionString()
    except Exception:
        return "python3.13-shim"


def initialize():
    """Initialize the Omniverse client."""
    return _hclient.initialize()


def shutdown():
    """Shut down the Omniverse client."""
    return _hclient.shutdown()