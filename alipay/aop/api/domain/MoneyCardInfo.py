#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardUseMethodInfo import CardUseMethodInfo
from alipay.aop.api.domain.UseDuration import UseDuration
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MoneyCardInfo(AlipayModel):
    effective_duration: Optional[str] = None
    hotline: Optional[str] = None
    limit_num: Optional[str] = None
    limit_type: Optional[str] = None
    origin_price: Optional[str] = None
    pids: Optional[str] = None
    remain_stock: Optional[str] = None
    sale_price: Optional[str] = None
    stock_num: Optional[str] = None
    support_withdraw: Optional[str] = None
    use_duration: Optional[UseDuration] = None
    use_method: Optional[List[CardUseMethodInfo]] = None
    use_type: Optional[str] = None
