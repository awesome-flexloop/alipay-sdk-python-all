#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppSmsgDataSyncModel(AlipayModel):
    data_one: Optional[str] = None
    data_two: Optional[str] = None
