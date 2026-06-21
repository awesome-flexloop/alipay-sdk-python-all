#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorNamelistSyncModel(AlipayModel):
    biz_tid: Optional[str] = None
    partner_block_id: Optional[str] = None
    reason: Optional[str] = None
    remark: Optional[str] = None
    scene_type: Optional[str] = None
    type: Optional[str] = None
    type_sub_code: Optional[str] = None
    user_block_id: Optional[str] = None
    user_open_id: Optional[str] = None
