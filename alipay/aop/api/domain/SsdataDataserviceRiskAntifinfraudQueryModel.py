#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SsdataDataserviceRiskAntifinfraudQueryModel(AlipayModel):
    apdid: Optional[str] = None
    ip: Optional[str] = None
    partner_id: Optional[str] = None
    phone: Optional[str] = None
    risk_code: Optional[str] = None
    scene_code: Optional[str] = None
    sys_version: Optional[str] = None
    umid: Optional[str] = None
