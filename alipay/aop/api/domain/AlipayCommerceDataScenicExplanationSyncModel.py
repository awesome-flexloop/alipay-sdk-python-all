#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScenicExplanationPoint import ScenicExplanationPoint
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataScenicExplanationSyncModel(AlipayModel):
    scenic_app_id: Optional[str] = None
    scenic_outer_id: Optional[str] = None
    scenic_points: Optional[List[ScenicExplanationPoint]] = None
    service_plugin_id: Optional[str] = None
