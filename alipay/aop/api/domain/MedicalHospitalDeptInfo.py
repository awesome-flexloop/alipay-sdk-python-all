#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalHospitalDeptInfo(AlipayModel):
    code: Optional[str] = None
    location: Optional[str] = None
    name: Optional[str] = None
    parent_name: Optional[str] = None
    partner_code: Optional[str] = None
