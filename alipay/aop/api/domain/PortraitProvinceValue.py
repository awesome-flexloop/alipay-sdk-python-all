#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PortraitCityValue import PortraitCityValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PortraitProvinceValue(AlipayModel):
    area_code: Optional[str] = None
    city_list: Optional[List[PortraitCityValue]] = None
    num: Optional[str] = None
    portrait_value: Optional[str] = None
