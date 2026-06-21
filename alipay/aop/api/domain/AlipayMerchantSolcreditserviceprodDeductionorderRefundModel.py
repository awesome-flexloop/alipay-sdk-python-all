#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantSolcreditserviceprodDeductionorderRefundModel(AlipayModel):
    amount: Optional[str] = None
    deduction_order_no: Optional[str] = None
    request_no: Optional[str] = None
