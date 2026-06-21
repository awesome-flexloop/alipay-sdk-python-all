#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FaceSearchUserInfo(AlipayModel):
    customuserid: Optional[str] = None
    merchantid: Optional[str] = None
    merchantuid: Optional[str] = None
    score: Optional[str] = None
