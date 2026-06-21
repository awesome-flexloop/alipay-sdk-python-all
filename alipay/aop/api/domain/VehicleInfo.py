#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehicleInfo(AlipayModel):
    company_id: Optional[str] = None
    vehicle_code: Optional[str] = None
    vehicle_subject_code: Optional[str] = None
