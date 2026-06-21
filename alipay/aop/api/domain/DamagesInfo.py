#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DamagesInfo(AlipayModel):
    create_time: Optional[str] = None
    damages_cash: Optional[str] = None
    damages_issue_type: Optional[str] = None
    damages_rate: Optional[str] = None
    damages_status: Optional[str] = None
    damages_type: Optional[str] = None
    deduction_order_id: Optional[str] = None
    payment_no: Optional[str] = None
