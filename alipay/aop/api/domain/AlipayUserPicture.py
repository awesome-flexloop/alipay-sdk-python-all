#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserPicture(AlipayModel):
    picture_type: Optional[str] = None
    picture_url: Optional[str] = None
