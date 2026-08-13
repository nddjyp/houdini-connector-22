# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
#
# Python 3.13 compatibility shim for omni.str.
# The carb C++ binding (_str.cpXXX.pyd) cannot be imported under Python 3.13.
# This empty shim keeps `import omni.str` working for the connector's python code.