#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcDeviceTripInfo(AlipayModel):
    biz_no: Optional[str] = None
    end_station_id_hex: Optional[str] = None
    end_time: Optional[str] = None
    start_station_id_hex: Optional[str] = None
    start_time: Optional[str] = None
    total_amount: Optional[str] = None
