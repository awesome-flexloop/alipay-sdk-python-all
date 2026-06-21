#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDeviceBindModel(AlipayModel):
    app_type: Optional[str] = None
    application_id: Optional[str] = None
    biz_tid: Optional[str] = None
    device_id_type: Optional[str] = None
    device_sn: Optional[str] = None
    equipment_type: Optional[str] = None
    external_id: Optional[str] = None
    external_id_secret: Optional[str] = None
    external_shop_id: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_id_type: Optional[str] = None
    mini_app_id: Optional[str] = None
    pid: Optional[str] = None
    shop_id: Optional[str] = None
    source: Optional[str] = None
    spi_app_id: Optional[str] = None
    supplier_id: Optional[str] = None
    terminal_bind_info: Optional[str] = None
