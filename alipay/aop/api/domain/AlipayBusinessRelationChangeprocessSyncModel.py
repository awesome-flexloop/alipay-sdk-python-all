#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessRelationChangeprocessSyncModel(AlipayModel):
    group_id: Optional[str] = None
    group_sub_type: Optional[str] = None
    group_type: Optional[str] = None
    process_status: Optional[str] = None
    process_target_id: Optional[str] = None
    process_target_type: Optional[str] = None
