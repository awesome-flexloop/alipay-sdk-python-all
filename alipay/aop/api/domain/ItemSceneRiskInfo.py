#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Reasons import Reasons
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemSceneRiskInfo(AlipayModel):
    risk_infos: Optional[List[Reasons]] = None
    scene: Optional[str] = None
    scene_code: Optional[str] = None
