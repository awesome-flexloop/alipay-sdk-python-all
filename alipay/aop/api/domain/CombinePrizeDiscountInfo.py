#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubPrizeDiscountInfo import SubPrizeDiscountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CombinePrizeDiscountInfo(AlipayModel):
    allow_voucher_split: Optional[str] = None
    discount_type: Optional[str] = None
    sub_prize_list: Optional[List[SubPrizeDiscountInfo]] = None
    total_amount: Optional[str] = None
