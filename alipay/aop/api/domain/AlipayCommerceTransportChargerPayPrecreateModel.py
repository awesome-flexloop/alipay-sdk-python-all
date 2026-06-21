#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerPayPrecreateModel(AlipayModel):
    connector_id: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    order_type: Optional[str] = None
    out_trade_no: Optional[str] = None
    station_id: Optional[str] = None
    station_name: Optional[str] = None
    subject: Optional[str] = None
    user_id: Optional[str] = None
    vin: Optional[str] = None
