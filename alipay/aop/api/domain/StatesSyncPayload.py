#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StatesSyncPayload(AlipayModel):
    device_id: Optional[str] = None
    online: Optional[str] = None
    states: Optional[str] = None
