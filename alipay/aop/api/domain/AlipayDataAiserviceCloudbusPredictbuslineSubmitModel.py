#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CloudbusRoute import CloudbusRoute
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusPredictbuslineSubmitModel(AlipayModel):
    app_version: Optional[str] = None
    city_code: Optional[str] = None
    partner_id: Optional[str] = None
    route_version: Optional[str] = None
    routes: Optional[List[CloudbusRoute]] = None
    title: Optional[str] = None
