#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsTokenWaybillQueryModel(AlipayModel):
    info_token: Optional[str] = None
    token_scene: Optional[str] = None
