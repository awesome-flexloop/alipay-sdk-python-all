#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppAuthInfo(AlipayModel):
    auth_app_id: Optional[str] = None
    auth_time: Optional[str] = None
    isv_app_id: Optional[str] = None
    mini_app_token: Optional[str] = None
