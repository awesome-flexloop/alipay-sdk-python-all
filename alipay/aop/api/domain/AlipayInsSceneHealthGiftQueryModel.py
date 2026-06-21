#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneHealthGiftQueryModel(AlipayModel):
    end_time: Optional[str] = None
    open_id: Optional[str] = None
    product_group_biz_type: Optional[str] = None
    source: Optional[str] = None
    start_time: Optional[str] = None
    user_id: Optional[str] = None
