#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppCommunityUserpromoSyncModel(AlipayModel):
    biz_data: Optional[str] = None
    scene_src: Optional[str] = None
    status: Optional[str] = None
    target_id: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
