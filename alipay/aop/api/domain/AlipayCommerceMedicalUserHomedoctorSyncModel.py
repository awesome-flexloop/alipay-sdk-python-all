#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalUserHomedoctorSyncModel(AlipayModel):
    aq_open_id: Optional[str] = None
    district_code: Optional[str] = None
    doctor_cert_no: Optional[str] = None
    doctor_cert_no_encrypt: Optional[str] = None
    doctor_group: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_organization: Optional[str] = None
    doctor_organization_id: Optional[str] = None
    doctor_real_name: Optional[str] = None
    doctor_real_name_encrypt: Optional[str] = None
    encrypt_type: Optional[str] = None
    sign_biz_id: Optional[str] = None
    sign_biz_type: Optional[str] = None
    sign_date: Optional[str] = None
    sign_end_date: Optional[str] = None
    sign_start_date: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    street_code: Optional[str] = None
    user_cert_no: Optional[str] = None
    user_cert_no_encrypt: Optional[str] = None
    user_real_name: Optional[str] = None
    user_real_name_encrypt: Optional[str] = None
