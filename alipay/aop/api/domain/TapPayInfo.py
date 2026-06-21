#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TapPayInfo(AlipayModel):
    payment_medium_type: Optional[str] = None
    total_discount_amount: Optional[str] = None
    total_discount_name: Optional[str] = None
