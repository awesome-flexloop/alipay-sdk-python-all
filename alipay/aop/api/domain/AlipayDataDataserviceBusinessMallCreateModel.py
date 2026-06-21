#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceBusinessMallCreateModel(AlipayModel):
    business_code: Optional[str] = None
    mall_distance: Optional[str] = None
    mall_latitude: Optional[str] = None
    mall_longitude: Optional[str] = None
    mall_name: Optional[str] = None
    partner_id: Optional[str] = None
