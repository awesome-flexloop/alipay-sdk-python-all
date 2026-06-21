#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopQueue(AlipayModel):
    max_queue_num: Optional[str] = None
    min_queue_num: Optional[str] = None
    queue_desc: Optional[str] = None
    queue_id: Optional[str] = None
    queue_name: Optional[str] = None
    queue_option: Optional[str] = None
    queue_prefix: Optional[str] = None
