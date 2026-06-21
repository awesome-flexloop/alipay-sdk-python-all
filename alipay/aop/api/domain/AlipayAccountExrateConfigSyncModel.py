#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountExrateConfigSyncModel(AlipayModel):
    task_context: Optional[str] = None
    task_status: Optional[str] = None
    task_type: Optional[str] = None
