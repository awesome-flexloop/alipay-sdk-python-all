#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataPrinterTokenGetModel(AlipayModel):
    client_id: Optional[str] = None
    grant_type: Optional[str] = None
    scope: Optional[str] = None
    secret: Optional[str] = None
