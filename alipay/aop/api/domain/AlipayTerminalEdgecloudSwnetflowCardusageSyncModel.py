#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTerminalEdgecloudSwnetflowCardusageSyncModel(AlipayModel):
    before_day_usage: Optional[str] = None
    before_month_usage: Optional[str] = None
    biling_cycle: Optional[str] = None
    credential_name: Optional[str] = None
    current_day_usage: Optional[str] = None
    current_month_usage: Optional[str] = None
    data_type: Optional[str] = None
    icc_id: Optional[str] = None
