#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Building import Building
from alipay.aop.api.domain.Businessarea import Businessarea
from alipay.aop.api.domain.Neighborhood import Neighborhood
from alipay.aop.api.domain.Streetnumber import Streetnumber
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Addresscomponent(AlipayModel):
    adcode: Optional[str] = None
    building: Optional[Building] = None
    business_areas: Optional[List[Businessarea]] = None
    city: Optional[str] = None
    citycode: Optional[str] = None
    country: Optional[str] = None
    district: Optional[str] = None
    neighborhood: Optional[Neighborhood] = None
    province: Optional[str] = None
    street_number: Optional[Streetnumber] = None
    towncode: Optional[str] = None
    township: Optional[str] = None
