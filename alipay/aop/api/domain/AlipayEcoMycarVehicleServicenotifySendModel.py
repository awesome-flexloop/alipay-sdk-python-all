#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VehicleToken import VehicleToken
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarVehicleServicenotifySendModel(AlipayModel):
    merchant_status_code: Optional[str] = None
    merchant_status_desc: Optional[str] = None
    open_id: Optional[str] = None
    service_operate_timestamp: Optional[str] = None
    service_status: Optional[str] = None
    service_type: Optional[str] = None
    system_timestamp: Optional[str] = None
    user_id: Optional[str] = None
    vehicle_open_id: Optional[str] = None
    vehicle_token: Optional[VehicleToken] = None
    vi_id: Optional[str] = None
