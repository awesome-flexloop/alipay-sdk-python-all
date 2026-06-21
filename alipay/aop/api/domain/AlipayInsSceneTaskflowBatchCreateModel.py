#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneTaskflowBatchCreateModel(AlipayModel):
    count: Optional[str] = None
    expire_time: Optional[str] = None
    extra_map: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
