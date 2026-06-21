#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubVenueModifyInfo import SubVenueModifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsVenueModifyModel(AlipayModel):
    address: Optional[str] = None
    area_code: Optional[str] = None
    bookable: Optional[str] = None
    city_code: Optional[str] = None
    desc: Optional[str] = None
    extra_service_url: Optional[str] = None
    join_type: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    opening_hours: Optional[str] = None
    out_venue_id: Optional[str] = None
    phone: Optional[str] = None
    picture_list: Optional[str] = None
    poi: Optional[str] = None
    poster: Optional[str] = None
    product_type_list: Optional[str] = None
    province_code: Optional[str] = None
    status: Optional[str] = None
    sub_venue_list: Optional[List[SubVenueModifyInfo]] = None
    tag_list: Optional[str] = None
    traffic: Optional[str] = None
    venue_id: Optional[str] = None
    venue_pid: Optional[str] = None
    venue_type: Optional[str] = None
