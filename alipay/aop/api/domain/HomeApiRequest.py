#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HomeApiContent import HomeApiContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HomeApiRequest(AlipayModel):
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    content: Optional[List[HomeApiContent]] = None
    node_code: Optional[str] = None
    user_id: Optional[str] = None
