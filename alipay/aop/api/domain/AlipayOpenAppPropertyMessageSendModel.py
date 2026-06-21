#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppPropertyMessageSendModel(AlipayModel):
    biz_id: Optional[str] = None
    community: Optional[str] = None
    content: Optional[str] = None
    date: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
    uid: Optional[str] = None
    url: Optional[str] = None
