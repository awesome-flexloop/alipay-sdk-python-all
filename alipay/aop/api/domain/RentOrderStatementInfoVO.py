#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentOrderStatementInfoVO(AlipayModel):
    actual_promo_amount: Optional[str] = None
    amount: Optional[str] = None
    installment_no: Optional[str] = None
    paid_amount: Optional[str] = None
    plan_pay_time: Optional[str] = None
    plan_promo_amount: Optional[str] = None
    reduction: Optional[str] = None
    statement_status: Optional[str] = None
    statement_type: Optional[str] = None
