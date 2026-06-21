#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyBkamcAntauthsignConsultModel(AlipayModel):
    cust_id: Optional[str] = None
    cust_type: Optional[str] = None
    prod_code: Optional[str] = None
