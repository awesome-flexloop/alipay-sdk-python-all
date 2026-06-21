#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SelectedStationInfoDTO(AlipayModel):
    address: Optional[str] = None
    area: Optional[str] = None
    city_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    province_name: Optional[str] = None
    real_shop_no: Optional[str] = None
    shop_name: Optional[str] = None
