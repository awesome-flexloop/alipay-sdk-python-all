#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChargeConnectorInfo(AlipayModel):
    connector_id: Optional[str] = None
    connector_name: Optional[str] = None
    connector_type: Optional[str] = None
    current: Optional[str] = None
    national_standard: Optional[str] = None
    power: Optional[str] = None
    voltage_lower_limit: Optional[str] = None
    voltage_upper_limit: Optional[str] = None
