#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssistantMsgRecordVO(AlipayModel):
    biz_type: Optional[str] = None
    content_id: Optional[str] = None
    gmt_published: Optional[str] = None
    name: Optional[str] = None
    status: Optional[str] = None
