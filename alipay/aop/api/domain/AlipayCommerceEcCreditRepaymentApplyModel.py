#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcCreditRepaymentApplyModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    asset_type: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
