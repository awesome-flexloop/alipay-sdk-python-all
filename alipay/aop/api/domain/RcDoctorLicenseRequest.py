#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcDoctorLicenseRequest(AlipayModel):
    doctor_id: Optional[str] = None
    doctor_name: Optional[str] = None
    gender: Optional[str] = None
    job_title: Optional[str] = None
    license_no: Optional[str] = None
    main_department: Optional[str] = None
    main_hospital: Optional[str] = None
    province: Optional[str] = None
    second_hos_list: Optional[str] = None
