#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AmountTypeSyncData(AlipayModel):
    discount_amount: Optional[str] = None
    discount_desc: Optional[str] = None
    has_alipay_trade: Optional[str] = None
    task_amount: Optional[str] = None
    task_desc: Optional[str] = None
    trade_no: Optional[str] = None
