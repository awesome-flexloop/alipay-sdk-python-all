#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KmsBakingSalesForecastDTO(AlipayModel):
    forecast_date: Optional[str] = None
    forecast_level: Optional[str] = None
    sku_id: Optional[str] = None
    t_plus_one: Optional[str] = None
    t_plus_three: Optional[str] = None
    t_plus_two: Optional[str] = None
