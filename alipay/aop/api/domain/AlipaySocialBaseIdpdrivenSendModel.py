#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseIdpdrivenSendModel(AlipayModel):
    asset_id: Optional[str] = None
    data: Optional[str] = None
    data_time: Optional[str] = None
