#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeNewloanarRepayApplyModel(AlipayModel):
    apply_repay_fee: Optional[str] = None
    apply_repay_int: Optional[str] = None
    apply_repay_penalty: Optional[str] = None
    apply_repay_prin: Optional[str] = None
    cust_iprole_id: Optional[str] = None
    loan_ar_no: Optional[str] = None
    repay_amt: Optional[str] = None
    repay_card_no: Optional[str] = None
    repay_type: Optional[str] = None
    request_id: Optional[str] = None
