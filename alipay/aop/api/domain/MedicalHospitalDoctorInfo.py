#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalHospitalDoctorInfo(AlipayModel):
    code: Optional[str] = None
    name: Optional[str] = None
    sex: Optional[str] = None
