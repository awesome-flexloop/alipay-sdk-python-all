#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReplyRecord(AlipayModel):
    content: Optional[str] = None
    gmt_create: Optional[str] = None
    images: Optional[str] = None
    replier_role: Optional[str] = None
    status: Optional[str] = None
