#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LackMaterial import LackMaterial
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceAdvancepaySyncModel(AlipayModel):
    advance_apply_desc: Optional[str] = None
    advance_apply_no: Optional[str] = None
    advance_apply_status: Optional[str] = None
    ant_apply_no: Optional[str] = None
    ant_policy_no: Optional[str] = None
    available_advance_amount: Optional[str] = None
    business_no: Optional[str] = None
    business_time: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    company_type: Optional[str] = None
    grant_serial_no: Optional[str] = None
    lack_materials: Optional[List[LackMaterial]] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    out_hospital_id: Optional[str] = None
    policy_no: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    supplement_tag: Optional[str] = None
    user_id: Optional[str] = None
