#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IdeployForecastData import IdeployForecastData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIdeployForcecastCreateModel(AlipayModel):
    forecast_data: Optional[IdeployForecastData] = None
    tnt_inst_id: Optional[str] = None
