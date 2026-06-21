#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultiDataOpenResult(AlipayModel):
    avg_num: Optional[str] = None
    feature_key: Optional[str] = None
    object_id: Optional[str] = None
    object_name: Optional[str] = None
    object_type: Optional[str] = None
    user_cnt: Optional[str] = None
    user_ratio: Optional[str] = None
