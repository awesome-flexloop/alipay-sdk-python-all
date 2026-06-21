#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportRidehailingAntforestenergySendModel(AlipayModel):
    ant_forest_order_id: Optional[str] = None
    car_no: Optional[str] = None
    ride_hailing_app_id: Optional[str] = None
    ride_hailing_order_id: Optional[str] = None
    ride_hailing_partner_id: Optional[str] = None
    trade_no: Optional[str] = None
