# Copyright (c) 2024 Contributors to the Eclipse Foundation
#
# See the NOTICE file(s) distributed with this work for additional
# information regarding copyright ownership.
#
# This program and the accompanying materials are made available under
# the terms of the Apache License, Version 2.0, which is available at
# https://www.apache.org/licenses/LICENSE-2.0
#
# SPDX-License-Identifier: Apache-2.0

'''
Export module routers
'''
from app.app_routers.overlay_handler_router import router as overlay_handler_router
from app.app_routers.subnets_manager_router import router as subnets_manager_router
from app.app_routers.m2m_token_router import router as m2m_token_router

# Export routers for use in the main application
__all__ = ["overlay_handler_router", "subnets_manager_router", "m2m_token_router"]
