#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CityVo import CityVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProvinceVo(AlipayModel):
    city_list: Optional[List[CityVo]] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
