#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanDeductApplyModel(AlipayModel):
    loan_apply_no: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    out_request_no: Optional[str] = None
