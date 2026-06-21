#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class YLBProfitDetailInfo(AlipayModel):
    day_profit: Optional[str] = None
    month_profit: Optional[str] = None
    total_profit: Optional[str] = None
    week_profit: Optional[str] = None
