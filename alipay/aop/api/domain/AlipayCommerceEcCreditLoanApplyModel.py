#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcCreditLoanApplyModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    credit_channel_code: Optional[str] = None
    enterprise_id: Optional[str] = None
    loan_amount: Optional[str] = None
    out_biz_no: Optional[str] = None
    remark: Optional[str] = None
