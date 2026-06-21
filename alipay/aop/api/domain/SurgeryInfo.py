#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SurgeryInfo(AlipayModel):
    surgery_anesthesia: Optional[str] = None
    surgery_date: Optional[str] = None
    surgery_desc: Optional[str] = None
    surgery_doctor: Optional[str] = None
    surgery_name: Optional[str] = None
