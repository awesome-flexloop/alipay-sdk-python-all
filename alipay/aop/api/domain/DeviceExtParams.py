#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceExtParams(AlipayModel):
    external_id: Optional[str] = None
    external_shop_id: Optional[str] = None
    isv_device_version_tag: Optional[str] = None
    payment_type: Optional[str] = None
    shop_name: Optional[str] = None
    shop_nick_name: Optional[str] = None
    source: Optional[str] = None
    spi_app_id: Optional[str] = None
    terminal_bind_info: Optional[str] = None
