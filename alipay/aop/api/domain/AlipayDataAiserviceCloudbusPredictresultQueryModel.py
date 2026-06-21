#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusPredictresultQueryModel(AlipayModel):
    app_version: Optional[str] = None
    min_volume: Optional[str] = None
    partner_id: Optional[str] = None
    plan_id: Optional[str] = None
    type: Optional[str] = None
