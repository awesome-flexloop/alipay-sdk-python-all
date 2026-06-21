#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserDetails(AlipayModel):
    user_change_mobile: Optional[str] = None
    user_mobile: Optional[str] = None
    user_name: Optional[str] = None
    user_relation: Optional[str] = None
