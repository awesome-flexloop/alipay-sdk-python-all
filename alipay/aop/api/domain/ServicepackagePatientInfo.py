#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServicepackagePatientInfo(AlipayModel):
    patient_age: Optional[str] = None
    patient_disease: Optional[str] = None
    patient_gender: Optional[str] = None
    patient_id: Optional[str] = None
    patient_name: Optional[str] = None
    patient_pic: Optional[str] = None
