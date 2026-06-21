#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogAftsCarIdentifyModel(AlipayModel):
    ext: Optional[str] = None
    h: Optional[str] = None
    kilometres: Optional[str] = None
    url: Optional[str] = None
    user_id: Optional[str] = None
    w: Optional[str] = None
    x: Optional[str] = None
    y: Optional[str] = None
