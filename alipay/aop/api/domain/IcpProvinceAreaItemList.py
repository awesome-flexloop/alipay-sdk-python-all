#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IcpCityAreaItemList import IcpCityAreaItemList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcpProvinceAreaItemList(AlipayModel):
    city_area_items: Optional[List[IcpCityAreaItemList]] = None
    code: Optional[str] = None
    name: Optional[str] = None
