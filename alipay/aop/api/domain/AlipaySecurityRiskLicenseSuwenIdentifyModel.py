#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RcDoctorLicenseRequest import RcDoctorLicenseRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskLicenseSuwenIdentifyModel(AlipayModel):
    biz_id: Optional[str] = None
    doctor_license_request: Optional[RcDoctorLicenseRequest] = None
    invoke_app_name: Optional[str] = None
    invoke_token: Optional[str] = None
    license_type: Optional[str] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None
