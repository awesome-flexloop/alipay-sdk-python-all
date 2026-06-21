#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NfcExpoActivityInfoVO(AlipayModel):
    activity_code: Optional[str] = None
    activity_name: Optional[str] = None
    address_detail: Optional[str] = None
    city_name: Optional[str] = None
    end_time: Optional[str] = None
    logo: Optional[str] = None
    province_name: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
