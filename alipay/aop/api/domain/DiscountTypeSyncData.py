#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountTypeSyncData(AlipayModel):
    discount_amount: Optional[str] = None
    discount_desc: Optional[str] = None
