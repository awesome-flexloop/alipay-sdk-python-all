#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstitutionVO import InstitutionVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanSideloanlendLendApplyModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    bank_card_id: Optional[str] = None
    candidate_credit_fund_supplier_list: Optional[List[InstitutionVO]] = None
    coupon_code_list: Optional[str] = None
    credit_apply_no: Optional[str] = None
    extension: Optional[str] = None
    loan_additional_process: Optional[str] = None
    loan_amount: Optional[str] = None
    loan_apply_no: Optional[str] = None
    loan_purpose: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    loan_type: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
    promotion_amount: Optional[str] = None
    repayment_day: Optional[str] = None
    repayment_method: Optional[str] = None
    verify_id: Optional[str] = None
