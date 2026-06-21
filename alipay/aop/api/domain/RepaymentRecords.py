#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepaymentRecords(AlipayModel):
    date: Optional[str] = None
    interest: Optional[str] = None
    overdue_interest: Optional[str] = None
    overdue_interest_penalty: Optional[str] = None
    overdue_principal: Optional[str] = None
    overdue_principal_penalty: Optional[str] = None
    principal: Optional[str] = None
    remarks: Optional[str] = None
    total_amount: Optional[str] = None
