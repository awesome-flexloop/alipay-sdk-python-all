#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalEcodeOpenQueryModel(AlipayModel):
    medical_code: Optional[str] = None
    org_no: Optional[str] = None
