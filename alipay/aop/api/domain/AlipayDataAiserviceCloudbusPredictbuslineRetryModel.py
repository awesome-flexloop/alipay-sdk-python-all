#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusPredictbuslineRetryModel(AlipayModel):
    app_version: Optional[str] = None
    city_code: Optional[str] = None
    partner_id: Optional[str] = None
    plan_id: Optional[str] = None
