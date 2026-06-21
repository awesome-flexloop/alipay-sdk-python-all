#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectPromotaskTakeModel(AlipayModel):
    biz_scene: Optional[str] = None
    group_mid: Optional[str] = None
    source_pid: Optional[str] = None
    take_time: Optional[str] = None
    target_value: Optional[str] = None
    task_code: Optional[str] = None
    task_id: Optional[str] = None
