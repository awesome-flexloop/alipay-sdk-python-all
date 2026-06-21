#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubVenueModifyInfo(AlipayModel):
    admission_requirement: Optional[str] = None
    announcement: Optional[str] = None
    bookable: Optional[str] = None
    desc: Optional[str] = None
    equipment_rental: Optional[str] = None
    facility_list: Optional[str] = None
    name: Optional[str] = None
    opening_hours: Optional[str] = None
    opt_type: Optional[str] = None
    out_sub_venue_id: Optional[str] = None
    payee_account: Optional[str] = None
    payment_method: Optional[str] = None
    payment_type: Optional[str] = None
    phone: Optional[str] = None
    picture_list: Optional[str] = None
    poster: Optional[str] = None
    product_type_list: Optional[str] = None
    promotion: Optional[str] = None
    status: Optional[str] = None
    sub_venue_id: Optional[str] = None
    sub_venue_pid: Optional[str] = None
    sub_venue_smid: Optional[str] = None
    tag_list: Optional[str] = None
    training: Optional[str] = None
    venue_type: Optional[str] = None
    vip: Optional[str] = None
