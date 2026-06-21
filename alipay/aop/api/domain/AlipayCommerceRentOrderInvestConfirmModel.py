#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderInvestConfirmModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    confirm_out_order_id: Optional[str] = None
    confirm_reason: Optional[str] = None
    confirm_result: Optional[str] = None
    confirm_time: Optional[str] = None
    confirm_type: Optional[str] = None
    loan_amount: Optional[str] = None
    order_id: Optional[str] = None
    repayment_interest_price: Optional[str] = None
    repayment_principal_price: Optional[str] = None
    repayment_total_price: Optional[str] = None
    royalty_period: Optional[str] = None
    royalty_stage: Optional[str] = None
    royalty_type: Optional[str] = None
