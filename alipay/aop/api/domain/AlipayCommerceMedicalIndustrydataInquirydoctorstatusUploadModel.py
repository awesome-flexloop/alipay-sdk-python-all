#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InqueryDoctorStatusData import InqueryDoctorStatusData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataInquirydoctorstatusUploadModel(AlipayModel):
    doctor_status_list: Optional[List[InqueryDoctorStatusData]] = None
    platform_code: Optional[str] = None
