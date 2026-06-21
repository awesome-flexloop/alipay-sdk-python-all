#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SceneMarketingContent import SceneMarketingContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneMarketingContentGroup(AlipayModel):
    data_list: Optional[List[SceneMarketingContent]] = None
    group_name: Optional[str] = None
    summary: Optional[str] = None
