#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehicleDashboardResult(AlipayModel):
    class_name: Optional[str] = None
    label: Optional[str] = None
    score: Optional[str] = None
