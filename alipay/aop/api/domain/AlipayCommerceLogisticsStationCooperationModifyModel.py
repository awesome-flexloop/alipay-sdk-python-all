#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsStationCooperationModifyModel(AlipayModel):
    event_type: Optional[str] = None
    open_id: Optional[str] = None
    station_brand_id: Optional[str] = None
    station_shop_id: Optional[str] = None
    station_user_id: Optional[str] = None
    user_id: Optional[str] = None
