#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeviceLocation import DeviceLocation
from alipay.aop.api.domain.ProductSize import ProductSize
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataIotdataIdpsolutionProductpriceQueryModel(AlipayModel):
    bar_code: Optional[str] = None
    brand: Optional[str] = None
    category_name_1: Optional[str] = None
    category_name_2: Optional[str] = None
    category_name_3: Optional[str] = None
    device_sn: Optional[str] = None
    goods_name: Optional[str] = None
    image: Optional[str] = None
    latitude: Optional[str] = None
    location: Optional[DeviceLocation] = None
    longitude: Optional[str] = None
    shop_id: Optional[str] = None
    size: Optional[ProductSize] = None
    specification: Optional[str] = None
