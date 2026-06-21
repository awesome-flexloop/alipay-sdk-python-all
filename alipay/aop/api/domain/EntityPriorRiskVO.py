#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EntityPriorRiskVO(AlipayModel):
    dispose_department: Optional[str] = None
    risk_detail: Optional[str] = None
    risk_level: Optional[str] = None
    risk_scene: Optional[str] = None
    risk_type: Optional[str] = None
