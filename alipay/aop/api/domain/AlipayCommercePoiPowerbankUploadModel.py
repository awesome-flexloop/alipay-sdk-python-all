#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePoiPowerbankUploadModel(AlipayModel):
    address_desc: Optional[str] = None
    can_borrow: Optional[str] = None
    can_borrow_cnt: Optional[str] = None
    contact_number: Optional[str] = None
    entity_code: Optional[str] = None
    entity_name: Optional[str] = None
    ext_properties: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    office_hours_desc: Optional[str] = None
    upload_time: Optional[str] = None
