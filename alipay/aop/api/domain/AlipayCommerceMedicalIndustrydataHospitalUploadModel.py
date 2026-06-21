#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HospitalData import HospitalData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataHospitalUploadModel(AlipayModel):
    hospital_list: Optional[List[HospitalData]] = None
    isv_pid: Optional[str] = None
    request_id: Optional[str] = None
