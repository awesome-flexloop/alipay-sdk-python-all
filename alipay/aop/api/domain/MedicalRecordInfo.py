#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalRecordInfo(AlipayModel):
    allergy: Optional[str] = None
    condition_desc: Optional[str] = None
    disease: Optional[str] = None
    gestation: Optional[str] = None
    height: Optional[str] = None
    hope_help: Optional[str] = None
    hospital: Optional[str] = None
    illness_history: Optional[str] = None
    medicine_condition: Optional[str] = None
    patient_course_time: Optional[str] = None
    weight: Optional[str] = None
