#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserElectronicidMerchantbarcodeCreateModel(AlipayModel):
    expire_time: Optional[str] = None
    type: Optional[str] = None
    unique_id: Optional[str] = None
