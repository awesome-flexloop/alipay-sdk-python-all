#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanSideloanlendCalcConsultModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    apply_loan_amount: Optional[str] = None
    calc_time: Optional[str] = None
    coupon_code_list: Optional[str] = None
    extension: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    loan_type: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
    repayment_method: Optional[str] = None
