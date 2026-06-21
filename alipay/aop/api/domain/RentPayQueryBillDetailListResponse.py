#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPayQueryBillDetailListResponse(AlipayModel):
    acc_amount: Optional[str] = None
    acc_pay_status: Optional[str] = None
    account_no: Optional[str] = None
    batch_no: Optional[str] = None
    description: Optional[str] = None
    draw_date: Optional[str] = None
    org_biz_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_cert_name: Optional[str] = None
    pay_cert_num: Optional[str] = None
    pay_cert_type: Optional[str] = None
    payment_date: Optional[str] = None
    rent_bank_name: Optional[str] = None
    rent_card_num: Optional[str] = None
    self_amount: Optional[str] = None
    settle_serial_no: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
