#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InqueryDoctorData import InqueryDoctorData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataInquirydoctorUploadModel(AlipayModel):
    doctor_list: Optional[List[InqueryDoctorData]] = None
    out_request_no: Optional[str] = None
    platform_code: Optional[str] = None
