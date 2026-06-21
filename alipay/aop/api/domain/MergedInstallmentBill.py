#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MergedInstallmentBill(AlipayModel):
    accounting_date: Optional[str] = None
    installment_end_date: Optional[str] = None
    unpaid_interest: Optional[str] = None
    unpaid_penalty: Optional[str] = None
    unpaid_principal: Optional[str] = None
    unpaid_total_amount: Optional[str] = None
