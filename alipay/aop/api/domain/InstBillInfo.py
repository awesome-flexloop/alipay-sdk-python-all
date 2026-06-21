#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstBillInfo(AlipayModel):
    balance: Optional[str] = None
    bill_amount: Optional[str] = None
    bill_date: Optional[str] = None
    bill_id: Optional[str] = None
    cache_key: Optional[str] = None
    charge_type: Optional[str] = None
    fine_amount: Optional[str] = None
