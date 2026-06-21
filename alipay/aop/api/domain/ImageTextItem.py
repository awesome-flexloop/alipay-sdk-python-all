#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ImageTextItem(AlipayModel):
    desc: Optional[str] = None
    image_url: Optional[str] = None
    msg_id: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
