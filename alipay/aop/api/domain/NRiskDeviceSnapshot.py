#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NRiskDeviceSnapshotExtInfo import NRiskDeviceSnapshotExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NRiskDeviceSnapshot(AlipayModel):
    customer_brand: Optional[str] = None
    device_type: Optional[str] = None
    ext_info: Optional[NRiskDeviceSnapshotExtInfo] = None
    last_trade_time: Optional[str] = None
    last_turn_on_time: Optional[str] = None
    poi_address: Optional[str] = None
    poi_name: Optional[str] = None
    sn: Optional[str] = None
