#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutOrderUserInfo(AlipayModel):
    user_name: Optional[str] = None
    user_phone: Optional[str] = None
    user_phone_type: Optional[str] = None
