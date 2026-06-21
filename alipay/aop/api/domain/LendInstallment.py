#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LendInstallment(AlipayModel):
    installment_end_date: Optional[str] = None
    installment_no: Optional[str] = None
    settle_time: Optional[str] = None
    status: Optional[str] = None
    unpaid_interest: Optional[str] = None
    unpaid_penalty: Optional[str] = None
    unpaid_principal: Optional[str] = None
