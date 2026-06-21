#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiseaseData import DiseaseData
from alipay.aop.api.domain.DoctorWorkInfo import DoctorWorkInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DoctorData(AlipayModel):
    academic_title: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_introduction: Optional[str] = None
    doctor_name: Optional[str] = None
    doctor_photo: Optional[str] = None
    doctor_tag: Optional[str] = None
    doctor_url: Optional[str] = None
    medical_practice_years: Optional[str] = None
    skilled_disease: Optional[List[DiseaseData]] = None
    skilled_disease_desc: Optional[str] = None
    work_info: Optional[List[DoctorWorkInfo]] = None
    work_time: Optional[str] = None
