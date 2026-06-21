#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PidShopInfo import PidShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitTool(AlipayModel):
    end_time: Optional[str] = None
    exclude_constraint_shops: Optional[str] = None
    pid_shops: Optional[List[PidShopInfo]] = None
    start_time: Optional[str] = None
