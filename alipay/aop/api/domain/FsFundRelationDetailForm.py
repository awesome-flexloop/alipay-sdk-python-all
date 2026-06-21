#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FsFundRelationDetailForm(AlipayModel):
    allowed_float_up: Optional[str] = None
    allows_skip_budget_deduction: Optional[str] = None
    ceiling_amount: Optional[str] = None
    fund_principal: Optional[str] = None
    fund_priority: Optional[str] = None
    fund_provider: Optional[str] = None
    fund_ratio: Optional[str] = None
    fund_type: Optional[str] = None
    fund_user_id: Optional[str] = None
