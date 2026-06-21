#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppSmartwearManagementSyncModel(AlipayModel):
    command: Optional[str] = None
    payload: Optional[str] = None
