#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppDeployResponse(AlipayModel):
    android_client_max: Optional[str] = None
    android_client_min: Optional[str] = None
    app_version: Optional[str] = None
    bundle_id: Optional[str] = None
    deploy_version: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    ios_client_max: Optional[str] = None
    ios_client_min: Optional[str] = None
    mini_app_id: Optional[str] = None
    package_size: Optional[str] = None
    status: Optional[str] = None
