#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberCardRefundDetail(AlipayModel):
    balance: Optional[str] = None
    order_id: Optional[str] = None
    principal_balance: Optional[str] = None
    record_time: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_benefit_amount: Optional[str] = None
    subtract_benefit_amount: Optional[str] = None
    subtract_discount_amount: Optional[str] = None
    subtract_voucher_amount: Optional[str] = None
