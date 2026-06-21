#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TipIotDeepeyeSnackRecognizePageResVo(AlipayModel):
    corr_rate: Optional[str] = None
    corr_session_cnt: Optional[str] = None
    device_cnt: Optional[str] = None
    device_id: Optional[str] = None
    dim: Optional[str] = None
    dt: Optional[str] = None
    isv_name: Optional[str] = None
    isv_pid: Optional[str] = None
    merchant_cnt: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_name: Optional[str] = None
    only_1_corr_session_cnt: Optional[str] = None
    only_1_session_cnt: Optional[str] = None
    select_rate: Optional[str] = None
    selectai_session_cnt: Optional[str] = None
    session_cnt: Optional[str] = None
    store_cnt: Optional[str] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
    time_period: Optional[str] = None
    top_1_corr_rate: Optional[str] = None
    top_1_corr_session_cnt: Optional[str] = None
    weigh_session_cnt: Optional[str] = None
