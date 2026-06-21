#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoImageOptimizeApplyModel(AlipayModel):
    background: Optional[str] = None
    height: Optional[str] = None
    images: Optional[str] = None
    industry: Optional[str] = None
    out_biz_id: Optional[str] = None
    template_id: Optional[str] = None
    width: Optional[str] = None
