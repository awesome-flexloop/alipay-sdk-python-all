#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PremiumPaymentDTO(AlipayModel):
    in_account_name: Optional[str] = None
    in_account_no: Optional[str] = None
    in_account_type: Optional[str] = None
    ins_pre_order_id: Optional[str] = None
    out_account_name: Optional[str] = None
    out_account_no: Optional[str] = None
    out_account_type: Optional[str] = None
    pay_bill_no: Optional[str] = None
    pay_channel: Optional[str] = None
    pay_fee: Optional[str] = None
    pay_order_no: Optional[str] = None
    pay_out_biz_no: Optional[str] = None
    pay_time: Optional[str] = None
    product_code: Optional[str] = None
    quote_id: Optional[str] = None
    recommend_flow_id: Optional[str] = None
