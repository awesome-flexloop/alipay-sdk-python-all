#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardDeductionorderBatchqueryModel(AlipayModel):
    card_id: Optional[str] = None
    card_type: Optional[str] = None
    deduction_end_date: Optional[str] = None
    deduction_order_type: Optional[str] = None
    deduction_start_date: Optional[str] = None
    deduction_status: Optional[str] = None
    open_id: Optional[str] = None
    order_end_date: Optional[str] = None
    order_start_date: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    shop_id: Optional[str] = None
    user_id: Optional[str] = None
