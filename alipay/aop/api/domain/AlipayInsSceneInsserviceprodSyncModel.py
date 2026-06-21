#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInsserviceprodSyncModel(AlipayModel):
    biz_data: Optional[str] = None
    cur_node: Optional[str] = None
    order_no: Optional[str] = None
    user_id: Optional[str] = None
