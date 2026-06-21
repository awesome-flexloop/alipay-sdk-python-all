#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishEstimatedInfo import KbdishEstimatedInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishEstimatedSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    kbdish_estimated_list: Optional[List[KbdishEstimatedInfo]] = None
    syn_type: Optional[str] = None
