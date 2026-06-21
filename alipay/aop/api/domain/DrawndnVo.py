#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DrawndnVo(AlipayModel):
    actual_collected_interest: Optional[str] = None
    balance: Optional[str] = None
    collected_principal_and_interest: Optional[str] = None
    credit_no: Optional[str] = None
    drawndn_date: Optional[str] = None
    drawndn_no: Optional[str] = None
    due_date: Optional[str] = None
    five_tier_classification: Optional[str] = None
    interest: Optional[str] = None
    interest_rate: Optional[str] = None
    lending_amount: Optional[str] = None
    overduce_terms: Optional[str] = None
    overdue_days: Optional[str] = None
    overdue_interest: Optional[str] = None
    overdue_interest_penalty: Optional[str] = None
    overdue_principal: Optional[str] = None
    overdue_principal_penalty: Optional[str] = None
    status: Optional[str] = None
