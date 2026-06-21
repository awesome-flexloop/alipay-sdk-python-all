#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrustBillOrder(AlipayModel):
    actual_total_amount: Optional[str] = None
    adjusted_amount: Optional[str] = None
    bill_name: Optional[str] = None
    bill_no: Optional[str] = None
    desc: Optional[str] = None
    original_total_amount: Optional[str] = None
    out_bill_no: Optional[str] = None
    remark: Optional[str] = None
    status: Optional[str] = None
