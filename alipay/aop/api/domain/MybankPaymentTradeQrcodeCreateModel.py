#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeQrcodeCreateModel(AlipayModel):
    account_category: Optional[str] = None
    account_type: Optional[str] = None
    amount: Optional[str] = None
    bank_name: Optional[str] = None
    biz_no: Optional[str] = None
    biz_scene: Optional[str] = None
    branch_inst_code: Optional[str] = None
    branch_name: Optional[str] = None
    channel: Optional[str] = None
    currency: Optional[str] = None
    enterprise_scheme_ar_no: Optional[str] = None
    inst_code: Optional[str] = None
    invalid_date: Optional[str] = None
    order_ext: Optional[str] = None
    personal_scheme_ar_no: Optional[str] = None
    qr_code_type: Optional[str] = None
    receipt_account_name: Optional[str] = None
    receipt_account_no: Optional[str] = None
