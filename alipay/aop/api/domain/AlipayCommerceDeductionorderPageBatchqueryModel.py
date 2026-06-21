#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDeductionorderPageBatchqueryModel(AlipayModel):
    card_id: Optional[str] = None
    card_name: Optional[str] = None
    deduction_end_date: Optional[str] = None
    deduction_order_id: Optional[str] = None
    deduction_start_date: Optional[str] = None
    deduction_status: Optional[str] = None
    merchant_pid: Optional[str] = None
    order_end_date: Optional[str] = None
    order_start_date: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    settle_status: Optional[str] = None
