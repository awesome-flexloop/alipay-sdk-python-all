#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyDeviceSaveModel(AlipayModel):
    action: Optional[str] = None
    device_id: Optional[str] = None
    device_name: Optional[str] = None
    device_type: Optional[str] = None
    enable_status: Optional[str] = None
    entrance_open_config: Optional[str] = None
    entrance_open_type: Optional[str] = None
    out_device_id: Optional[str] = None
    support_open: Optional[str] = None
