#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainPrepaymentApplyModel(AlipayModel):
    buyer: Optional[Member] = None
    ext_data: Optional[str] = None
    loan_pay_amount: Optional[str] = None
    out_order_no: Optional[str] = None
    request_id: Optional[str] = None
    self_pay_amount: Optional[str] = None
