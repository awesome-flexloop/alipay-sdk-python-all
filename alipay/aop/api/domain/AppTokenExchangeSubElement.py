#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppTokenExchangeSubElement(AlipayModel):
    app_auth_token: Optional[str] = None
    app_refresh_token: Optional[str] = None
    auth_app_id: Optional[str] = None
    expires_in: Optional[str] = None
    re_expires_in: Optional[str] = None
    user_id: Optional[str] = None
