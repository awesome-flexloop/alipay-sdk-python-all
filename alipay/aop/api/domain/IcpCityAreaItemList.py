#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IcpDistrictAreaItemList import IcpDistrictAreaItemList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcpCityAreaItemList(AlipayModel):
    code: Optional[str] = None
    district_area_items: Optional[List[IcpDistrictAreaItemList]] = None
    name: Optional[str] = None
