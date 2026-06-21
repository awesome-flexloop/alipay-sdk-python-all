#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppAppcontentItemDeleteModel(AlipayModel):
    biz_unique_id: Optional[str] = None
    item_id: Optional[str] = None
