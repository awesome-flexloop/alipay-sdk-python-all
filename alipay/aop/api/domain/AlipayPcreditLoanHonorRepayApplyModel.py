#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanHonorRepayApplyModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    budget_amount: Optional[str] = None
    budget_interest: Optional[str] = None
    budget_penalty: Optional[str] = None
    budget_principal: Optional[str] = None
    budget_type: Optional[str] = None
    channel_customer_id: Optional[str] = None
    open_id: Optional[str] = None
    out_order_no: Optional[str] = None
    out_trace_id: Optional[str] = None
    product_code: Optional[str] = None
    repay_amount: Optional[str] = None
    repay_no: Optional[str] = None
    request_source: Optional[str] = None
    total_violate_fee: Optional[str] = None
