#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenXlightCrowdChildLevelOne import OpenXlightCrowdChildLevelOne
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenXlightCrowdCategory(AlipayModel):
    children: Optional[List[OpenXlightCrowdChildLevelOne]] = None
    name: Optional[str] = None
    tag_id: Optional[str] = None
    user_num: Optional[str] = None
