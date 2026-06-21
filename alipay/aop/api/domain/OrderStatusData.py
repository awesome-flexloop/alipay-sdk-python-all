#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderStatusData(AlipayModel):
    order_id: Optional[str] = None
    reject_reason: Optional[str] = None
    status: Optional[str] = None
