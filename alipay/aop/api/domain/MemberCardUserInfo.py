#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberCardUserInfo(AlipayModel):
    birthday: Optional[str] = None
    gender: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    open_time: Optional[str] = None
    user_id: Optional[str] = None
