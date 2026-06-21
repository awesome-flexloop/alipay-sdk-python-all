#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogAivisionrecgAiuseinfoQueryModel(AlipayModel):
    device_id: Optional[str] = None
    dim: Optional[str] = None
    end_time: Optional[str] = None
    merchant_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
    store_id: Optional[str] = None
    time_period: Optional[str] = None
