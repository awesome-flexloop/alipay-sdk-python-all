#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMerchantDeviceCrashinfoUploadModel(AlipayModel):
    event_time: Optional[str] = None
    extend_info: Optional[str] = None
    hardware_version: Optional[str] = None
    log_time: Optional[str] = None
    message_type: Optional[str] = None
    product: Optional[str] = None
    shop_id: Optional[str] = None
    sn_id: Optional[str] = None
