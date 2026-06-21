#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataexchangeDtmorsepordSyncModel(AlipayModel):
    data: Optional[str] = None
    extent_info: Optional[str] = None
    mid: Optional[str] = None
    operate_type: Optional[str] = None
