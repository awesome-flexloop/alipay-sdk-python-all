#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MyBkAccountVO import MyBkAccountVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeLoanschemeFullQueryModel(AlipayModel):
    alipay_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    apply_amt: Optional[str] = None
    apply_date: Optional[str] = None
    credit_no: Optional[str] = None
    cust_group: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    loan_policy_code: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    promo_tools: Optional[str] = None
    repay_mode: Optional[str] = None
    sale_pd_code: Optional[str] = None
    trans_in_account: Optional[MyBkAccountVO] = None
