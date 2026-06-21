#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReplyRecordResponse(AlipayModel):
    content: Optional[str] = None
    gmt_create: Optional[str] = None
    images: Optional[str] = None
    replier_name: Optional[str] = None
    replier_role: Optional[str] = None
