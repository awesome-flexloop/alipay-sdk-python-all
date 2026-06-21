#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTerminalEdgecloudSwnetflowRechargeSyncModel(AlipayModel):
    status: Optional[str] = None
    trace_no: Optional[str] = None
