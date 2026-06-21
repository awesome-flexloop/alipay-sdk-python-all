#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWaterUsertaskdetailQueryModel(AlipayModel):
    task_id: Optional[str] = None
    user_task_id: Optional[str] = None
