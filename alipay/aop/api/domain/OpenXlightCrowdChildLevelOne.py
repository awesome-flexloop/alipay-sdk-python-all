#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenXlightCrowdChildLevelTwo import OpenXlightCrowdChildLevelTwo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenXlightCrowdChildLevelOne(AlipayModel):
    children: Optional[List[OpenXlightCrowdChildLevelTwo]] = None
    name: Optional[str] = None
    tag_id: Optional[str] = None
    user_num: Optional[str] = None
