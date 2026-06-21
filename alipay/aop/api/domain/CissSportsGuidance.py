#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CissSportsGuidance(AlipayModel):
    attention: Optional[str] = None
    exercise_intensity: Optional[str] = None
    exercise_points: Optional[str] = None
    exercise_type: Optional[str] = None
    exercise_type_id: Optional[str] = None
    id: Optional[str] = None
