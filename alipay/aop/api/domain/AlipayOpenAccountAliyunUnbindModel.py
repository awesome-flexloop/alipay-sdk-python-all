#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAccountAliyunUnbindModel(AlipayModel):
    bind_id: Optional[str] = None
    havana_bind_station: Optional[str] = None
    pk: Optional[str] = None
