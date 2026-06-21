#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstallmentVO import InstallmentVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstallmentBill(AlipayModel):
    installment_end_date: Optional[str] = None
    installment_list: Optional[List[InstallmentVO]] = None
    status: Optional[str] = None
    unpaid_interest: Optional[str] = None
    unpaid_penalty: Optional[str] = None
    unpaid_principal: Optional[str] = None
    unpaid_total_amount: Optional[str] = None
