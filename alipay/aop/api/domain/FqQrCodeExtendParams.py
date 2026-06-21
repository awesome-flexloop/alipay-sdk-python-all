#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FqQrCodeExtendParams(AlipayModel):
    bind_type: Optional[str] = None
    fq_num: Optional[str] = None
    scene_tag: Optional[str] = None
