#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAgentBehaviorModifyModel(AlipayModel):
    behavior: Optional[str] = None
    custom_id: Optional[str] = None
    instance_id: Optional[str] = None
