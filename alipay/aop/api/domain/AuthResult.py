#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthResult(AlipayModel):
    access_token: Optional[str] = None
    expires_in: Optional[str] = None
    open_id: Optional[str] = None
    re_expires_in: Optional[str] = None
    user_id: Optional[str] = None
