#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChargeOrderInfo(AlipayModel):
    connector_id: Optional[str] = None
    equipment_id: Optional[str] = None
    station_id: Optional[str] = None
    trade_time: Optional[str] = None
