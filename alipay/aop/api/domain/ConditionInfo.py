#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TagInfo import TagInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConditionInfo(AlipayModel):
    identity: Optional[str] = None
    operator: Optional[str] = None
    priority: Optional[str] = None
    tag_list: Optional[List[TagInfo]] = None
