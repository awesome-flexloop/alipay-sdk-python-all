#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExpenseBillItem(AlipayModel):
    account_id: Optional[str] = None
    account_name: Optional[str] = None
    account_open_id: Optional[str] = None
    amount: Optional[str] = None
    charge_ou: Optional[str] = None
    direction: Optional[str] = None
    occurrence_time: Optional[str] = None
    product_code: Optional[str] = None
    product_name: Optional[str] = None
    serial_no: Optional[str] = None
