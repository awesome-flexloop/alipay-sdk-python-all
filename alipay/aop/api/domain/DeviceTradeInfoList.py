#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceTradeInfoList(AlipayModel):
    biz_tid: Optional[str] = None
    dau: Optional[str] = None
    device_face_trade_dau: Optional[str] = None
    device_face_trade_dau_d_value: Optional[str] = None
    device_name: Optional[str] = None
    device_sn: Optional[str] = None
    device_status: Optional[str] = None
    face_trade_cnt: Optional[str] = None
    face_trd_amt: Optional[str] = None
    face_trd_cnt_rate: Optional[str] = None
    face_trd_user_cnt_rate: Optional[str] = None
    face_trd_user_cnt_rate_d_value: Optional[str] = None
    gmt_active: Optional[str] = None
    iot_trd_up: Optional[str] = None
    iot_trd_user_cnt: Optional[str] = None
    iot_trd_user_cnt_d_value: Optional[str] = None
    max_dt: Optional[str] = None
    merchant_pid: Optional[str] = None
    shop_id: Optional[str] = None
    trade_amt: Optional[str] = None
    trade_cnt: Optional[str] = None
