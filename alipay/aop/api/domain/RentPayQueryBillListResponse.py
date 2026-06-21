#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPayQueryBillListResponse(AlipayModel):
    account_no: Optional[str] = None
    bank_name: Optional[str] = None
    bank_no: Optional[str] = None
    batch_no: Optional[str] = None
    batch_total_amount: Optional[str] = None
    description: Optional[str] = None
    payment_date: Optional[str] = None
    settle_serial_no: Optional[str] = None
