#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantSolcreditserviceprodDeductionorderCreateModel(AlipayModel):
    deduction_amount: Optional[str] = None
    deduction_reason: Optional[str] = None
    deduction_type: Optional[str] = None
    order_no: Optional[str] = None
    request_no: Optional[str] = None
