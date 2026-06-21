#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectPromotaskSyncModel(AlipayModel):
    biz_scene: Optional[str] = None
    group_mid: Optional[str] = None
    source_pid: Optional[str] = None
    task_code: Optional[str] = None
    task_end_time: Optional[str] = None
    task_id: Optional[str] = None
    task_state: Optional[str] = None
