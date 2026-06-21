#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PosDiscountDetail import PosDiscountDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosBillPayChannel(AlipayModel):
    channel_type: Optional[str] = None
    discount_details: Optional[List[PosDiscountDetail]] = None
    ext_info: Optional[str] = None
    operator: Optional[str] = None
    out_pay_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_no: Optional[str] = None
    pay_time: Optional[str] = None
    receipt_amount: Optional[str] = None
    trade_no: Optional[str] = None
    user_identity: Optional[str] = None
