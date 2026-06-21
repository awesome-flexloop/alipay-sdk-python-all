#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class YLBPriceDetailInfo(AlipayModel):
    price_date: Optional[str] = None
    sevendays_yeild_rate: Optional[str] = None
    tenthousand_income: Optional[str] = None
