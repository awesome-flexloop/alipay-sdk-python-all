#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNpromoactivityStatusSyncModel(AlipayModel):
    biz_time: Optional[str] = None
    in_advance_ps: Optional[str] = None
    in_advance_reason_code: Optional[str] = None
    operate_type: Optional[str] = None
    status: Optional[str] = None
    sub_activity_id: Optional[str] = None
