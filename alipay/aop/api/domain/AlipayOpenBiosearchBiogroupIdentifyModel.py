#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenBiosearchBiogroupIdentifyModel(AlipayModel):
    biz_id: Optional[str] = None
    compare_level: Optional[str] = None
    content: Optional[str] = None
    group_id: Optional[str] = None
    scene: Optional[str] = None
    top_n: Optional[str] = None
