# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
#
# Python 3.13 compatibility shim for omni.core.
# The carb C++ binding (_core.cpXXX.pyd) cannot be imported under Python 3.13.
# This empty shim keeps `import omni.core` working for the connector's python code.