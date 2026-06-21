#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EndowmentOrder(AlipayModel):
    apply_amount: Optional[str] = None
    order_id: Optional[str] = None
    pay_time: Optional[str] = None
    ta_request_id: Optional[str] = None
