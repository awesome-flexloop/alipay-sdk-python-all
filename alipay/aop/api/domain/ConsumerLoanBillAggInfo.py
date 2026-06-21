#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanBillAggInfo(AlipayModel):
    current_repay_amount: Optional[str] = None
    expanditure_publish_date: Optional[str] = None
    expire_days: Optional[str] = None
    last_total_principal_amount: Optional[str] = None
    next_repay_amount: Optional[str] = None
    next_repay_date: Optional[str] = None
    repay_date: Optional[str] = None
    special_account: Optional[str] = None
    status: Optional[str] = None
