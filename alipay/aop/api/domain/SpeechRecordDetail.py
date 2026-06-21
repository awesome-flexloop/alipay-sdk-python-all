#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpeechRecordDetail(AlipayModel):
    alipay_plan_id: Optional[str] = None
    device_address: Optional[str] = None
    device_city: Optional[str] = None
    device_district: Optional[str] = None
    device_ip: Optional[str] = None
    device_latitude: Optional[str] = None
    device_longitude: Optional[str] = None
    device_online_time: Optional[str] = None
    device_os_version: Optional[str] = None
    device_province: Optional[str] = None
    device_sdk_version: Optional[str] = None
    device_sn: Optional[str] = None
    device_sound: Optional[str] = None
    device_supplier_id: Optional[str] = None
    out_plan_end_time: Optional[str] = None
    out_plan_id: Optional[str] = None
    out_plan_start_time: Optional[str] = None
    scan_type: Optional[str] = None
    smid: Optional[str] = None
    speech_content: Optional[str] = None
    speech_event: Optional[str] = None
    speech_id: Optional[str] = None
    speech_result: Optional[str] = None
    speech_result_msg: Optional[str] = None
    speech_scene: Optional[str] = None
    speech_time: Optional[str] = None
    trade_channel: Optional[str] = None
    trade_no: Optional[str] = None
