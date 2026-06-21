#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcAuthorizationTokenCreateModel(AlipayModel):
    auth_code: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    refresh_token: Optional[str] = None
