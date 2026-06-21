#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubPrizeDiscountInfo(AlipayModel):
    exist_discount_threshold: Optional[str] = None
    reduce_amount: Optional[str] = None
    threshold_amount: Optional[str] = None
