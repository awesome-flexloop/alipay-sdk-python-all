#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EtcDeviceCardCheckInfo import EtcDeviceCardCheckInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcDeviceMsgInfo(AlipayModel):
    active_status: Optional[str] = None
    battery_percent: Optional[str] = None
    bios_version: Optional[str] = None
    biz_time: Optional[str] = None
    card_no: Optional[str] = None
    device_no: Optional[str] = None
    device_status: Optional[str] = None
    device_version: Optional[str] = None
    error_list: Optional[List[EtcDeviceCardCheckInfo]] = None
    etc_switch_status: Optional[str] = None
    fourth_generation_signal_percent: Optional[str] = None
    gps_signal_percent: Optional[str] = None
    interval: Optional[str] = None
    sku_code: Optional[str] = None
    sound_status: Optional[str] = None
