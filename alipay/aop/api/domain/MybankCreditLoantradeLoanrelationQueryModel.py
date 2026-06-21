#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeLoanrelationQueryModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    ext_params: Optional[str] = None
    loan_policy_code: Optional[str] = None
    name: Optional[str] = None
    product_code: Optional[str] = None
