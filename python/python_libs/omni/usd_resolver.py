# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
#
# Omniverse Houdini Connector - Python 3.13 compatibility shim for omni.usd_resolver.
#
# The real omni.usd_resolver C++ binding is not available under Python 3.13.
# This shim only provides the small subset used by the HUSD output processors.


def set_checkpoint_message(message):
    """Set the checkpoint comment message.

    In the Python 3.13 shim this is a no-op; checkpoint creation is not
    supported because the underlying omni.usd_resolver C++ binding is not
    loadable.
    """
    pass


def clear_checkpoint_message():
    """Clear the checkpoint comment message. No-op in this shim."""
    pass
