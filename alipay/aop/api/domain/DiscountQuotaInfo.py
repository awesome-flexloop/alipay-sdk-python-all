#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountQuotaInfo(AlipayModel):
    remain_money: Optional[str] = None
    remain_times: Optional[str] = None
    trade_no: Optional[str] = None
