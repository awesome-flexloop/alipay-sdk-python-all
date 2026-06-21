#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HmProductInfo(AlipayModel):
    product_amount: Optional[str] = None
    product_code: Optional[str] = None
    product_count: Optional[str] = None
    product_name: Optional[str] = None
