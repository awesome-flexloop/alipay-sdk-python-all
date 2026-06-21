#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsVenueSimpleModifyModel(AlipayModel):
    address: Optional[str] = None
    admission_requirement: Optional[str] = None
    announcement: Optional[str] = None
    area_code: Optional[str] = None
    bookable: Optional[str] = None
    city_code: Optional[str] = None
    desc: Optional[str] = None
    equipment_rental: Optional[str] = None
    extra_service_url: Optional[str] = None
    facility_list: Optional[str] = None
    join_type: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    opening_hours: Optional[str] = None
    out_venue_id: Optional[str] = None
    payee_account: Optional[str] = None
    payment_method: Optional[str] = None
    payment_type: Optional[str] = None
    phone: Optional[str] = None
    picture_list: Optional[str] = None
    poi: Optional[str] = None
    poster: Optional[str] = None
    product_type_list: Optional[str] = None
    promotion: Optional[str] = None
    province_code: Optional[str] = None
    rec_price: Optional[str] = None
    status: Optional[str] = None
    sub_venue_pid: Optional[str] = None
    sub_venue_smid: Optional[str] = None
    tag_list: Optional[str] = None
    traffic: Optional[str] = None
    training: Optional[str] = None
    venue_id: Optional[str] = None
    venue_pid: Optional[str] = None
    venue_type: Optional[str] = None
    vip: Optional[str] = None
