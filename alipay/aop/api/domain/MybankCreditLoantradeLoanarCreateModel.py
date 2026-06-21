#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MyBkAccountVO import MyBkAccountVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeLoanarCreateModel(AlipayModel):
    account_ext_no: Optional[str] = None
    account_fin_code: Optional[str] = None
    account_fin_name: Optional[str] = None
    account_fin_type: Optional[str] = None
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    account_no_open_id: Optional[str] = None
    account_type: Optional[str] = None
    alipay_id: Optional[str] = None
    apply_amt: Optional[str] = None
    bsn_no: Optional[str] = None
    bsn_type: Optional[str] = None
    credit_no: Optional[str] = None
    cust_group: Optional[str] = None
    grant_channel: Optional[str] = None
    industry: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    loan_policy_code: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    need_check_account_same_name: Optional[str] = None
    need_sign_contract: Optional[str] = None
    open_id: Optional[str] = None
    pd_code: Optional[str] = None
    pd_version: Optional[str] = None
    promo_tools: Optional[str] = None
    repay_account: Optional[MyBkAccountVO] = None
    repay_mode: Optional[str] = None
    request_id: Optional[str] = None
    sign: Optional[str] = None
    trans_memo: Optional[str] = None
