#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EntityBasicInfo(AlipayModel):
    address_desc: Optional[str] = None
    category_code: Optional[str] = None
    city: Optional[str] = None
    contact_number: Optional[str] = None
    entity_code: Optional[str] = None
    entity_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    office_hours_desc: Optional[str] = None
    open_day: Optional[str] = None
    province: Optional[str] = None
    rent_free_time: Optional[str] = None
    rent_max_price: Optional[str] = None
    rent_price: Optional[str] = None
    rent_price_unit: Optional[str] = None
    rent_price_unit_cnt: Optional[str] = None
    suburb: Optional[str] = None
