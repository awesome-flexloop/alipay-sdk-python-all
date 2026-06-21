#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtccardTradeSyncModel(AlipayModel):
    card_id: Optional[str] = None
    en_station_id: Optional[str] = None
    en_station_name: Optional[str] = None
    en_time: Optional[str] = None
    ex_station_id: Optional[str] = None
    ex_station_name: Optional[str] = None
    ex_time: Optional[str] = None
    fee: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    trade_id: Optional[str] = None
