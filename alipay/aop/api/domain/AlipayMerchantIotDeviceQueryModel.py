#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIotDeviceQueryModel(AlipayModel):
    biz_tid: Optional[str] = None
    device_id_type: Optional[str] = None
    device_sn: Optional[str] = None
    supplier_id: Optional[str] = None
