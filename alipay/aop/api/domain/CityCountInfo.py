#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpIndicatorCityCountInfo import EpIndicatorCityCountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CityCountInfo(AlipayModel):
    member_province: Optional[List[EpIndicatorCityCountInfo]] = None
    nephew_province: Optional[List[EpIndicatorCityCountInfo]] = None
    unrelated_province: Optional[List[EpIndicatorCityCountInfo]] = None
