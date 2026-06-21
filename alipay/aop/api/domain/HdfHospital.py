#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HdfHospital(AlipayModel):
    consultation_credentials: Optional[str] = None
    credentials_number: Optional[str] = None
    faculty_name: Optional[str] = None
    hospital_name: Optional[str] = None
