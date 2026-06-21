#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeductionOrderPageProcessorResponse(AlipayModel):
    card_name: Optional[str] = None
    deduction_amount: Optional[str] = None
    deduction_order_date: Optional[str] = None
    deduction_order_id: Optional[str] = None
    deduction_status: Optional[str] = None
    deduction_time: Optional[str] = None
    merchant_name: Optional[str] = None
    open_id: Optional[str] = None
    settle_status: Optional[str] = None
    user_id: Optional[str] = None
