#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinanceBillInfo(AlipayModel):
    bill_state: Optional[str] = None
    bill_type: Optional[str] = None
    detail_info: Optional[str] = None
    finance_bill_id: Optional[str] = None
