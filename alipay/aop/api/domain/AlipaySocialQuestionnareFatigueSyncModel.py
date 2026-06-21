#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialQuestionnareFatigueSyncModel(AlipayModel):
    biz_time: Optional[str] = None
    channel_type: Optional[str] = None
    open_id: Optional[str] = None
    qstn_id: Optional[str] = None
    sync_type: Optional[str] = None
    user_id: Optional[str] = None
