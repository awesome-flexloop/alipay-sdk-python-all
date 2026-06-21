#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppTestapiiSyncModel(AlipayModel):
    in_1: Optional[str] = None
    in_2: Optional[str] = None
