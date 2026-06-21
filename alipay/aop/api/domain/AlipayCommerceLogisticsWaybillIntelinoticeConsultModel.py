#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LogisticsSPIParamInfo import LogisticsSPIParamInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsWaybillIntelinoticeConsultModel(AlipayModel):
    channel: Optional[str] = None
    data: Optional[List[LogisticsSPIParamInfo]] = None
    scene: Optional[str] = None
