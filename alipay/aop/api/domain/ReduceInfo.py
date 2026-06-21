#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReduceInfo(AlipayModel):
    brand_name: Optional[str] = None
    consume_amt: Optional[str] = None
    consume_store_name: Optional[str] = None
    payment_time: Optional[str] = None
    promo_amt: Optional[str] = None
    user_name: Optional[str] = None
