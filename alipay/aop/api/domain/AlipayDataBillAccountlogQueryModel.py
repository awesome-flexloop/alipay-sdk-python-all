#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataBillAccountlogQueryModel(AlipayModel):
    agreement_no: Optional[str] = None
    agreement_product_code: Optional[str] = None
    alipay_order_no: Optional[str] = None
    bill_user_id: Optional[str] = None
    end_time: Optional[str] = None
    merchant_order_no: Optional[str] = None
    open_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
    trans_code: Optional[str] = None
