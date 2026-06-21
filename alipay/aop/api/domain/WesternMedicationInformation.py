#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WesternMedicationInformation(AlipayModel):
    dosage: Optional[str] = None
    medical_name: Optional[str] = None
    remark: Optional[str] = None
    spec: Optional[str] = None
    usage: Optional[str] = None
