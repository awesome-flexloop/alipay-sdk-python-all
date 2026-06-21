#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniDeploypackageQueryModel(AlipayModel):
    bundle_id: Optional[str] = None
    channel: Optional[str] = None
    client: Optional[str] = None
    diu: Optional[str] = None
    env: Optional[str] = None
    existed: Optional[str] = None
    gray_rules: Optional[str] = None
    local_app_info: Optional[str] = None
    open_id: Optional[str] = None
    platform: Optional[str] = None
    prefer_local: Optional[str] = None
    protocol: Optional[str] = None
    query: Optional[str] = None
    req_mode: Optional[str] = None
    sdk: Optional[str] = None
    stable_rpc: Optional[str] = None
    system: Optional[str] = None
    user_id: Optional[str] = None
