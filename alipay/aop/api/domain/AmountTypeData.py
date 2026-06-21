#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZMGoOutDiscountInfo import ZMGoOutDiscountInfo
from alipay.aop.api.domain.ZMGoTradeInfo import ZMGoTradeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AmountTypeData(AlipayModel):
    name: Optional[str] = None
    out_discount_infos: Optional[List[ZMGoOutDiscountInfo]] = None
    trade_info: Optional[ZMGoTradeInfo] = None
