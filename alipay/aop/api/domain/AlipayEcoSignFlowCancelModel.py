#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoSignFlowCancelModel(AlipayModel):
    flow_id: Optional[str] = None
    revoke_reason: Optional[str] = None
