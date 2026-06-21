#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TinyAppMsgVO(AlipayModel):
    desc: Optional[str] = None
    image: Optional[str] = None
    image_id: Optional[str] = None
    image_url: Optional[str] = None
    tiny_app_id: Optional[str] = None
    tiny_app_logo: Optional[str] = None
    tiny_app_name: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
