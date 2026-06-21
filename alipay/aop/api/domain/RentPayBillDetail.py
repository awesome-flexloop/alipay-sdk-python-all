#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPayBillDetail(AlipayModel):
    bill_time: Optional[str] = None
    deposit_fee: Optional[str] = None
    other_fee: Optional[str] = None
    rent_fee: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
