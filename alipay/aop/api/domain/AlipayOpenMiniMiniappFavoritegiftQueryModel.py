#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityQueryInfo import ActivityQueryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMiniappFavoritegiftQueryModel(AlipayModel):
    activity_list: Optional[List[ActivityQueryInfo]] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
