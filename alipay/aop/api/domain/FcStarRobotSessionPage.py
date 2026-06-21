#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FcStarRobotSession import FcStarRobotSession
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FcStarRobotSessionPage(AlipayModel):
    count: Optional[str] = None
    page: Optional[str] = None
    page_size: Optional[str] = None
    result_obj: Optional[List[FcStarRobotSession]] = None
    total_pages: Optional[str] = None
