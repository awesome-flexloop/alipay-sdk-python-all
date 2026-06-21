#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IncomeDistributionTransInInfo(AlipayModel):
    allocate_rate: Optional[str] = None
    bank_branch_code: Optional[str] = None
    bank_branch_name: Optional[str] = None
    digit_currency_inst: Optional[str] = None
    trans_in_account_no: Optional[str] = None
    trans_in_account_type: Optional[str] = None
    trans_in_cert_no: Optional[str] = None
    trans_in_cert_type: Optional[str] = None
    trans_in_name: Optional[str] = None
