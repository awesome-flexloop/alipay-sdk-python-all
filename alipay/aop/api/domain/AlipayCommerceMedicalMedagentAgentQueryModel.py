#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedagentAgentQueryModel(AlipayModel):
    department: Optional[str] = None
    doctor: Optional[str] = None
    hospital_name: Optional[str] = None
