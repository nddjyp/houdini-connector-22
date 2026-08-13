# SPDX-FileCopyrightText: Copyright (c) 2020-2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: LicenseRef-NvidiaProprietary
#
# NVIDIA CORPORATION, its affiliates and licensors retain all intellectual
# property and proprietary rights in and to this material, related
# documentation and any modifications thereto. Any use, reproduction,
# disclosure or distribution of this material and related documentation
# without an express license agreement from NVIDIA CORPORATION or
# its affiliates is strictly prohibited.

import os
import sys

__path__ = __import__("pkgutil").extend_path(__path__, __name__)


def _add_dll_search_paths():
    """Add directories that contain DLLs required by the compiled homni.client
    extension module.  Python 3.8+ uses safe DLL loading by default, so
    extension modules do not automatically search PATH for dependencies.
    """
    if sys.platform != "win32":
        return

    homni = os.environ.get("HOMNI")
    if not homni:
        return

    omni_root = os.environ.get("OMNI_ROOT", os.path.join(homni, "omni"))
    dirs = [
        os.path.join(omni_root, "lib"),
        os.path.join(omni_root, "omni_client_library"),
        os.path.join(omni_root, "omni_usd_resolver"),
    ]

    # Houdini bin directory is needed for libUT.dll and related HDK libraries.
    houdini_bin = os.environ.get("HOUDINI_BIN")
    if houdini_bin:
        dirs.append(houdini_bin)
    else:
        # Derive from hython executable location when running inside Houdini.
        exe_dir = os.path.dirname(sys.executable)
        if os.path.basename(exe_dir).lower() == "bin":
            dirs.append(exe_dir)

    for d in dirs:
        if os.path.isdir(d):
            try:
                os.add_dll_directory(d)
            except (OSError, AttributeError):
                # Already added or not supported on this Python build.
                pass


_add_dll_search_paths()
del _add_dll_search_paths
