#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ImageMsgVO(AlipayModel):
    height: Optional[str] = None
    image_id: Optional[str] = None
    width: Optional[str] = None
