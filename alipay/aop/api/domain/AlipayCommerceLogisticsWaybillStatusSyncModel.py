#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ParamInfo import ParamInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsWaybillStatusSyncModel(AlipayModel):
    channel: Optional[str] = None
    data: Optional[List[ParamInfo]] = None
    scene: Optional[str] = None
