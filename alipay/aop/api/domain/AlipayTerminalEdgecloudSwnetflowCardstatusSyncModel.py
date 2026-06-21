#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTerminalEdgecloudSwnetflowCardstatusSyncModel(AlipayModel):
    after_os_status: Optional[str] = None
    after_status: Optional[str] = None
    before_os_status: Optional[str] = None
    before_status: Optional[str] = None
    biling_cycle: Optional[str] = None
    credential_name: Optional[str] = None
    data_type: Optional[str] = None
    icc_id: Optional[str] = None
