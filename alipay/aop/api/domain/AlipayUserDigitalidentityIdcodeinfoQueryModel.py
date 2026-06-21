#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserDigitalidentityIdcodeinfoQueryModel(AlipayModel):
    qr_code: Optional[str] = None
    scene_type: Optional[str] = None
    sub_merchant_id: Optional[str] = None
