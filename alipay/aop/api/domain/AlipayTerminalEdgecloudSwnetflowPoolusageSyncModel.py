#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTerminalEdgecloudSwnetflowPoolusageSyncModel(AlipayModel):
    biling_cycle: Optional[str] = None
    credential_name: Optional[str] = None
    data_type: Optional[str] = None
    pool_id: Optional[str] = None
    rest_flow: Optional[str] = None
    total_flow: Optional[str] = None
    usage_ratio: Optional[str] = None
