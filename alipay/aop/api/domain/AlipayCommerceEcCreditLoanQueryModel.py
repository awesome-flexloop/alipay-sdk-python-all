#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcCreditLoanQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    end_date: Optional[str] = None
    enterprise_id: Optional[str] = None
    loan_status: Optional[str] = None
    start_date: Optional[str] = None
