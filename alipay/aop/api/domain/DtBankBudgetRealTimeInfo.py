#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankBudgetRealTimeInfo(AlipayModel):
    refund_amount: Optional[str] = None
    remaining_budget: Optional[str] = None
    send_amount: Optional[str] = None
    send_count: Optional[str] = None
    used_amount: Optional[str] = None
    used_count: Optional[str] = None
