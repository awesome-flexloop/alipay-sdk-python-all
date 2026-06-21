#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppMiniTemplatemessageBatchsendModel(AlipayModel):
    crowd_code: Optional[str] = None
    data: Optional[str] = None
    page: Optional[str] = None
    schedule_send_time: Optional[str] = None
    template_id: Optional[str] = None
