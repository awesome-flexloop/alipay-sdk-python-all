#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityDeliveryidentityDetectModel(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    community_id: Optional[str] = None
    community_name: Optional[str] = None
    company_code: Optional[str] = None
    company_name: Optional[str] = None
    delivery_open_id: Optional[str] = None
    delivery_user_id: Optional[str] = None
