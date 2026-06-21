#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ForwardOrderInfo(AlipayModel):
    description: Optional[str] = None
    order_create_time: Optional[str] = None
    order_type: Optional[str] = None
    out_order_expect_time: Optional[str] = None
    self_order_expect_time: Optional[str] = None
