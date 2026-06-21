#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsuranceMaterialInfo import InsuranceMaterialInfo
from alipay.aop.api.domain.InsurancePreAuthInfo import InsurancePreAuthInfo
from alipay.aop.api.domain.InsuranceVisitInfo import InsuranceVisitInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceTpaclaimstatusNotifyModel(AlipayModel):
    apply_time: Optional[str] = None
    biz_no: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    claim_amount: Optional[str] = None
    claim_application_biz_no: Optional[str] = None
    claim_application_form_url: Optional[str] = None
    claim_no: Optional[str] = None
    claim_note_url: Optional[str] = None
    claim_status: Optional[str] = None
    company_type: Optional[str] = None
    direct_pay_quota: Optional[str] = None
    dplan_code: Optional[str] = None
    dplan_name: Optional[str] = None
    insured_cert_no: Optional[str] = None
    insured_cert_type: Optional[str] = None
    insured_name: Optional[str] = None
    material_list: Optional[List[InsuranceMaterialInfo]] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    policy_no: Optional[str] = None
    pre_auth_info_list: Optional[List[InsurancePreAuthInfo]] = None
    reject_reason: Optional[str] = None
    tpa_id: Optional[str] = None
    user_id: Optional[str] = None
    visit_info: Optional[InsuranceVisitInfo] = None
