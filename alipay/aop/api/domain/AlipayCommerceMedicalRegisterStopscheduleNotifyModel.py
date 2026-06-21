#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalRegisterStopscheduleNotifyModel(AlipayModel):
    date: Optional[str] = None
    hospital_id: Optional[str] = None
    isv_code: Optional[str] = None
    notify_type: Optional[str] = None
    number_ids: Optional[str] = None
    platform_code: Optional[str] = None
    reason: Optional[str] = None
    register_ids: Optional[str] = None
    stop_prop: Optional[str] = None
    type: Optional[str] = None
