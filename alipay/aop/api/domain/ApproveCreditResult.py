#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstallmentMetaInfo import InstallmentMetaInfo
from alipay.aop.api.domain.LoanChargeInfo import LoanChargeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApproveCreditResult(AlipayModel):
    charge_info_list: Optional[List[LoanChargeInfo]] = None
    credit_amt: Optional[str] = None
    credit_no: Optional[str] = None
    credit_term: Optional[str] = None
    expire_date: Optional[str] = None
    instal_int_rate: Optional[List[InstallmentMetaInfo]] = None
    loan_term: Optional[str] = None
    repay_modes: Optional[List[InstallmentMetaInfo]] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
