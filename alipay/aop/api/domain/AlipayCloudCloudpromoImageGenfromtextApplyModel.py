#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoImageGenfromtextApplyModel(AlipayModel):
    height: Optional[str] = None
    image_num: Optional[str] = None
    industry: Optional[str] = None
    negative_prompt: Optional[str] = None
    out_biz_id: Optional[str] = None
    prompt: Optional[str] = None
    width: Optional[str] = None
