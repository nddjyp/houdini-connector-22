# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
#
# Omniverse Houdini Connector - Python 3.13 compatibility shim package.
#
# Houdini 22.0.368 ships Python 3.13, but the NVIDIA prebuilt omni Python
# bindings (omni.client, omni.log, omni.core, omni.str, ...) are only built for
# cp39..cp312 and cannot be imported under Python 3.13.
#
# This package provides pure-Python shims for the omni.* modules that the
# connector relies on, backed by the C++ homni.client bindings (which ARE
# built for Python 3.13).  This directory is placed on PYTHONPATH ahead of the
# carb bindings-python directory so the shims take precedence.
__path__ = __import__("pkgutil").extend_path(__path__, __name__)