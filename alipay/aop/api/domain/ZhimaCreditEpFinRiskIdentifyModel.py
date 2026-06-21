#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpFinRiskIdentifyModel(AlipayModel):
    biz_scene: Optional[str] = None
    params: Optional[str] = None
    request_id: Optional[str] = None
    risk_scene: Optional[str] = None
