#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LifeServiceOrderBaseInfo(AlipayModel):
    merchant_order_id: Optional[str] = None
    order_create_time: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
