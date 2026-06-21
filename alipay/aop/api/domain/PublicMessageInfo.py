#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ImageTextItem import ImageTextItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PublicMessageInfo(AlipayModel):
    articles: Optional[List[ImageTextItem]] = None
    message_id: Optional[str] = None
    send_time: Optional[str] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
