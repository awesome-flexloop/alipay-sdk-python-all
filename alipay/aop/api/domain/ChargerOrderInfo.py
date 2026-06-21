#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChargerOrderInfo(AlipayModel):
    charging_end_time: Optional[str] = None
    charging_start_time: Optional[str] = None
    connector_id: Optional[str] = None
    elec_amount: Optional[str] = None
    out_trade_no: Optional[str] = None
    power: Optional[str] = None
    service_amount: Optional[str] = None
    station_id: Optional[str] = None
    total_amount: Optional[str] = None
