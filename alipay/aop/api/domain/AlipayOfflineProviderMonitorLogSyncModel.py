#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ISVLogSync import ISVLogSync
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderMonitorLogSyncModel(AlipayModel):
    logs: Optional[List[ISVLogSync]] = None
