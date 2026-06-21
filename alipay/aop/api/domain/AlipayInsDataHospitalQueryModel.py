#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsDataHospitalQueryModel(AlipayModel):
    city: Optional[str] = None
    hospital_name: Optional[str] = None
