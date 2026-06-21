#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaidOuterCardPurchaseInfoDTO(AlipayModel):
    action_date: Optional[str] = None
    alipay_trade_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    price: Optional[str] = None
    source: Optional[str] = None
