#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportCarbonDataQueryModel(AlipayModel):
    biz_date_end: Optional[str] = None
    biz_date_start: Optional[str] = None
    biz_scene: Optional[str] = None
    city_code: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
