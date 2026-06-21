#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataPrinterTaskSubmitModel(AlipayModel):
    access_token: Optional[str] = None
    client_id: Optional[str] = None
    client_secret: Optional[str] = None
    content: Optional[str] = None
    device_sn: Optional[str] = None
    origin_id: Optional[str] = None
