#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsLinkGetModel(AlipayModel):
    expressman_alipay_logon_id: Optional[str] = None
    logistics_biz_scene_action: Optional[str] = None
    merchant_request_source: Optional[str] = None
    merchant_station_code: Optional[str] = None
    merchant_station_expressman_id: Optional[str] = None
    merchant_station_name: Optional[str] = None
    merchant_station_shop_id: Optional[str] = None
