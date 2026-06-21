#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniPlanOperateModifyModel(AlipayModel):
    scene: Optional[str] = None
    type_list: Optional[str] = None
