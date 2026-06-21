#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PubApiConnectorInfo(AlipayModel):
    connector_id: Optional[str] = None
    connector_name: Optional[str] = None
    connector_status: Optional[str] = None
    connector_type: Optional[str] = None
    current: Optional[str] = None
    park_no: Optional[str] = None
    power: Optional[str] = None
    station_charger_type: Optional[str] = None
    voltage_lower_limits: Optional[str] = None
    voltage_upper_limits: Optional[str] = None
