#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmMiniappServiceurlQueryModel(AlipayModel):
    biz_tag: Optional[str] = None
    force_use_bc_chat: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
