#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HospitalDTO(AlipayModel):
    hospital_id: Optional[str] = None
    hospital_name: Optional[str] = None
    level: Optional[str] = None
    ownership: Optional[str] = None
