#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserAdvanceInfo(AlipayModel):
    consult_result: Optional[str] = None
    user_alipay_parking_allow_advance: Optional[str] = None
    user_wait_repayment_amount: Optional[str] = None
    user_wait_repayment_order_count: Optional[str] = None
