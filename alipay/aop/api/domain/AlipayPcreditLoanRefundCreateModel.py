#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanRefundCreateModel(AlipayModel):
    loan_apply_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    repay_amt: Optional[str] = None
    req_id: Optional[str] = None
