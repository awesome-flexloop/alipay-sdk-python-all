#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskContentResultGetModel(AlipayModel):
    app_scene: Optional[str] = None
    app_scene_data_id: Optional[str] = None
    event_id: Optional[str] = None
