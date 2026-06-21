#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EsignResult(AlipayModel):
    agreement_id: Optional[str] = None
    agreement_url: Optional[str] = None
    apply_dutiable_mode_enum: Optional[str] = None
    contractor_code: Optional[str] = None
    contractor_name: Optional[str] = None
    employee_alipay_logon_id: Optional[str] = None
    employee_identification: Optional[str] = None
    employee_identification_open_id: Optional[str] = None
    employer_code: Optional[str] = None
    identification_in_belonging_employer: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_salary_mode_enum: Optional[str] = None
    sign_time: Optional[str] = None
    status: Optional[str] = None
    tax_optimization_mode: Optional[str] = None
    termination_time: Optional[str] = None
    two_party_status: Optional[str] = None
