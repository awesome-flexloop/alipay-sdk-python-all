#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExternalBillInfoResult(AlipayModel):
    alipay_bill_id: Optional[str] = None
    bill_amount: Optional[str] = None
    bill_date_desc: Optional[str] = None
    bill_date_end: Optional[str] = None
    bill_date_start: Optional[str] = None
    biz_type: Optional[str] = None
    expiry_date: Optional[str] = None
    fee_type: Optional[str] = None
    fine_amount: Optional[str] = None
    fine_date: Optional[str] = None
    memo: Optional[str] = None
    merchant_code: Optional[str] = None
    object_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    release_date: Optional[str] = None
    sequence: Optional[str] = None
    service_amount: Optional[str] = None
    status: Optional[str] = None
    sub_biz_type: Optional[str] = None
    total_amount: Optional[str] = None
