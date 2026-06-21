#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PointAddressInfo import PointAddressInfo
from alipay.aop.api.domain.PointBusinessTime import PointBusinessTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotPointModifyModel(AlipayModel):
    address: Optional[PointAddressInfo] = None
    business_time: Optional[List[PointBusinessTime]] = None
    contact_mobile: Optional[str] = None
    contact_phone: Optional[str] = None
    device_sn: Optional[str] = None
    out_device_point_id: Optional[str] = None
    point_category_code: Optional[str] = None
    point_group: Optional[str] = None
    point_name: Optional[str] = None
