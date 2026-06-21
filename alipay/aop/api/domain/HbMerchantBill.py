#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HbMerchantBill(AlipayModel):
    discount_amount: Optional[str] = None
    out_order_no: Optional[str] = None
    period_num: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trade_time: Optional[str] = None
