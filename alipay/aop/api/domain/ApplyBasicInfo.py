#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsuranceClauseInfo import InsuranceClauseInfo
from alipay.aop.api.domain.InsurancePersonInfo import InsurancePersonInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplyBasicInfo(AlipayModel):
    amount: Optional[str] = None
    apply_info: Optional[InsurancePersonInfo] = None
    beneficiary_info: Optional[InsurancePersonInfo] = None
    insurance_clause: Optional[InsuranceClauseInfo] = None
    insure_end_date: Optional[str] = None
    insure_start_date: Optional[str] = None
    insured_info: Optional[InsurancePersonInfo] = None
    premium: Optional[str] = None
    rate: Optional[str] = None
    related_order_no: Optional[str] = None
