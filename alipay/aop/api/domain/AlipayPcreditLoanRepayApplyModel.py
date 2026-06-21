#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanRepayApplyModel(AlipayModel):
    back_url: Optional[str] = None
    loan_out_biz_no_list: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_request_no: Optional[str] = None
    repay_amt: Optional[str] = None
    repay_type: Optional[str] = None
