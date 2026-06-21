#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLiveInteractiveStateModifyModel(AlipayModel):
    alipay_live_id: Optional[str] = None
    interactive_status: Optional[str] = None
    interactive_type: Optional[str] = None
    jump_url: Optional[str] = None
    show_num: Optional[str] = None
