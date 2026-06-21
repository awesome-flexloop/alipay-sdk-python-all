#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaymentVoucherRechargeInfo import PaymentVoucherRechargeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherBudgetInfo(AlipayModel):
    amount: Optional[str] = None
    budget_type: Optional[str] = None
    recharge_info: Optional[PaymentVoucherRechargeInfo] = None
