#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SingleDynamicData(AlipayModel):
    expire: Optional[str] = None
    ext_param: Optional[str] = None
    priority: Optional[str] = None
    unique_id: Optional[str] = None
