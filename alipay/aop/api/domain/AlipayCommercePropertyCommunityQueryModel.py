#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyCommunityQueryModel(AlipayModel):
    city_code: Optional[str] = None
    community_name: Optional[str] = None
    district_code: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    province_code: Optional[str] = None
