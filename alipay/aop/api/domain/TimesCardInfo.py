#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BreakCostsInfo import BreakCostsInfo
from alipay.aop.api.domain.UseDuration import UseDuration
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimesCardInfo(AlipayModel):
    break_costs_info: Optional[BreakCostsInfo] = None
    funding_model: Optional[str] = None
    limit_num: Optional[str] = None
    limit_type: Optional[str] = None
    remain_stock: Optional[str] = None
    stock_num: Optional[str] = None
    support_withdraw: Optional[str] = None
    use_duration: Optional[UseDuration] = None
