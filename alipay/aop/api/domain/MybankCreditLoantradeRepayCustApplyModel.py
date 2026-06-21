#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MyBkAccountVO import MyBkAccountVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeRepayCustApplyModel(AlipayModel):
    apply_repay_fee: Optional[str] = None
    apply_repay_int: Optional[str] = None
    apply_repay_pre_fee: Optional[str] = None
    apply_repay_prin: Optional[str] = None
    discount_amt: Optional[str] = None
    ext_data: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    loan_ar_no: Optional[str] = None
    prom_tools: Optional[str] = None
    repay_account: Optional[MyBkAccountVO] = None
    repay_type: Optional[str] = None
    request_id: Optional[str] = None
