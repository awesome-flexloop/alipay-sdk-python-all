#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationPartnerSettleSignModel(AlipayModel):
    address: Optional[str] = None
    channel_id: Optional[str] = None
    city_code: Optional[str] = None
    company_name: Optional[str] = None
    contact_email: Optional[str] = None
    contact_name: Optional[str] = None
    contact_phone: Optional[str] = None
    district_code: Optional[str] = None
    province_code: Optional[str] = None
    remark: Optional[str] = None
    roles: Optional[str] = None
