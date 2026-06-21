#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstallmentPlan(AlipayModel):
    end_date: Optional[str] = None
    installment_no: Optional[str] = None
    interest: Optional[str] = None
    principal: Optional[str] = None
    promotion_amount: Optional[str] = None
    total_amount: Optional[str] = None
