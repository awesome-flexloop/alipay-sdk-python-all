#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderEquipmentAuthQuerybypageModel(AlipayModel):
    begin_time: Optional[str] = None
    device_type: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    merchant_pid: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
