#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanRepayResultQueryModel(AlipayModel):
    out_biz_no: Optional[str] = None
    out_request_no: Optional[str] = None
    repay_receipt_no: Optional[str] = None
