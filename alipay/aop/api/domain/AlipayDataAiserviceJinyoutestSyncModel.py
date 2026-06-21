#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JinyouTestFive import JinyouTestFive
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceJinyoutestSyncModel(AlipayModel):
    t_1_f: Optional[JinyouTestFive] = None
    t_1_n: Optional[str] = None
    t_1_openid: Optional[str] = None
    t_1_y: Optional[str] = None
