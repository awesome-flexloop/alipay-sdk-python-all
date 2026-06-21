#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogAivisionstoredShopUnbindModel(AlipayModel):
    device_sn: Optional[str] = None
    isv_pid: Optional[str] = None
    reason: Optional[str] = None
    shop_pid: Optional[str] = None
