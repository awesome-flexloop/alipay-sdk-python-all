#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneContentCommunityAlivemsgNotifyModel(AlipayModel):
    live_id: Optional[str] = None
    live_status: Optional[str] = None
    tb_user_id: Optional[str] = None
