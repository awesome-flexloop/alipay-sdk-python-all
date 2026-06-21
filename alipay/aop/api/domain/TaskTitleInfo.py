#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskTitleInfo(AlipayModel):
    remain_point_amount: Optional[str] = None
    shop_name: Optional[str] = None
