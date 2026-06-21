#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DoctorData import DoctorData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataDoctorUploadModel(AlipayModel):
    doctor_list: Optional[List[DoctorData]] = None
    isv_pid: Optional[str] = None
    request_id: Optional[str] = None
