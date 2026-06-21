#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessHoursDesc import BusinessHoursDesc
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationPoiVendingUploadModel(AlipayModel):
    address_desc: Optional[str] = None
    business_hours_desc: Optional[List[BusinessHoursDesc]] = None
    category_code: Optional[str] = None
    contact_number: Optional[str] = None
    enabled: Optional[str] = None
    entity_code: Optional[str] = None
    entity_name: Optional[str] = None
    ext_infos: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    upload_time: Optional[str] = None
