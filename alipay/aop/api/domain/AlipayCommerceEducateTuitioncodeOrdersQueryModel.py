#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTuitioncodeOrdersQueryModel(AlipayModel):
    include_plans: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    scene: Optional[str] = None
    smid: Optional[str] = None
    status: Optional[str] = None
