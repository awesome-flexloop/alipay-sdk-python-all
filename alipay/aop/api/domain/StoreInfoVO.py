#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessDateDTO import BusinessDateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StoreInfoVO(AlipayModel):
    address: Optional[str] = None
    business_category: Optional[str] = None
    business_dates: Optional[BusinessDateDTO] = None
    city_name: Optional[str] = None
    contact_tel: Optional[str] = None
    delivery_way: Optional[str] = None
    env_img_list: Optional[str] = None
    facade_img: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mi_code: Optional[str] = None
    mi_name: Optional[str] = None
    mi_state: Optional[str] = None
    status: Optional[str] = None
    store_code: Optional[str] = None
    store_logo: Optional[str] = None
    store_name: Optional[str] = None
