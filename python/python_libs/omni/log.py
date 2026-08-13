# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
#
# Omniverse Houdini Connector - Python 3.13 compatibility shim for omni.log.
#
# The carb omni.log C++ binding (_log.cpXXX.pyd) cannot be imported under
# Python 3.13.  This pure-Python shim provides the small subset of omni.log
# that the connector's homni.logging module relies on:
#   - omni.log.Level enum
#   - omni.log.get_log() returning an object with add_message_consumer() /
#     remove_message_consumer().
#
# Real message routing to the C++ carb logger is not available; this shim only
# keeps imports working so the rest of the startup chain can proceed.

import enum


class Level(enum.IntEnum):
    """Maps to omni.log.Level values."""
    VERBOSE = 0
    INFO = 1
    WARN = 2
    ERROR = 3
    FATAL = 4


class _MessageConsumerManager:
    """Minimal stand-in for the object returned by omni.log.get_log()."""

    def __init__(self):
        self._consumers = []

    def add_message_consumer(self, consumer):
        """Register a message consumer. Returns a consumer handle."""
        handle = len(self._consumers)
        self._consumers.append(consumer)
        return handle

    def remove_message_consumer(self, consumer):
        """Remove a previously registered message consumer."""
        try:
            self._consumers.remove(consumer)
        except ValueError:
            pass


class ILogMessageConsumer:
    """Placeholder type used only for type annotations in homni.logging."""


_global_log = _MessageConsumerManager()


def get_log():
    """Return the global log object."""
    return _global_log


def log(level, msg, channel=None, origin_stack_depth=1):
    """Log a message. In the shim this is a no-op passthrough to the Python
    logging module if available."""
    try:
        import logging as _logging
        _logging.getLogger(channel or "omni.log").log(
            _logging.DEBUG + int(level) * 10, msg
        )
    except Exception:
        pass


def info(msg, channel=None):
    log(Level.INFO, msg, channel)


def warn(msg, channel=None):
    log(Level.WARN, msg, channel)


def error(msg, channel=None):
    log(Level.ERROR, msg, channel)