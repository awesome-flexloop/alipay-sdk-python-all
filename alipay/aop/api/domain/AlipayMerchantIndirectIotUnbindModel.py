#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectIotUnbindModel(AlipayModel):
    device_id: Optional[str] = None
    mode: Optional[str] = None
    smid: Optional[str] = None
    supplier_id: Optional[str] = None
