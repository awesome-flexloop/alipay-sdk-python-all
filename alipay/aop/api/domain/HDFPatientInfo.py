#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFPatientInfo(AlipayModel):
    birthday: Optional[str] = None
    patient_id: Optional[str] = None
    patient_name: Optional[str] = None
    sex: Optional[str] = None
