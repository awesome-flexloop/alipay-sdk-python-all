#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecyleBlackAddress import RecyleBlackAddress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleBlackList(AlipayModel):
    address: Optional[RecyleBlackAddress] = None
    forbidden_reason: Optional[str] = None
    forbidden_time: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    user_id: Optional[str] = None
