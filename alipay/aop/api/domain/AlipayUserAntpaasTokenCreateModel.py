#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntpaasTokenCreateModel(AlipayModel):
    bind_mobile: Optional[str] = None
    country: Optional[str] = None
    login_password: Optional[str] = None
    logon_id: Optional[str] = None
    need_supply: Optional[str] = None
    security_password: Optional[str] = None
    source: Optional[str] = None
    user_type: Optional[str] = None
