#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SelectedBillInfo(AlipayModel):
    bill_id: Optional[str] = None
    billkey: Optional[str] = None
    cache_key: Optional[str] = None
    pay_amount: Optional[str] = None
