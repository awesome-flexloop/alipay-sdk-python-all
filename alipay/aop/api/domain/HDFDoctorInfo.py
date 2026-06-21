#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFDoctorInfo(AlipayModel):
    doctor_name: Optional[str] = None
    head_image: Optional[str] = None
    sex: Optional[str] = None
