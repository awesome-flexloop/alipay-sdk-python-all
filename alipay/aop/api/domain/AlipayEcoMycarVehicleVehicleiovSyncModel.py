#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VehicleIovData import VehicleIovData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarVehicleVehicleiovSyncModel(AlipayModel):
    ext_info: Optional[str] = None
    iov_datas: Optional[List[VehicleIovData]] = None
    iov_seq_no: Optional[str] = None
    open_id: Optional[str] = None
    system_timestamp: Optional[str] = None
    user_id: Optional[str] = None
    vehicle_open_id: Optional[str] = None
    vi_id: Optional[str] = None
