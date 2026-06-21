#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMaterialProcessApplyModel(AlipayModel):
    height: Optional[str] = None
    images: Optional[str] = None
    out_biz_id: Optional[str] = None
    scene: Optional[str] = None
    template_id: Optional[str] = None
    width: Optional[str] = None
