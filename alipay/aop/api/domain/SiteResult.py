#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SiteItem import SiteItem
from alipay.aop.api.domain.SitePlanItem import SitePlanItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SiteResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[List[SiteItem]] = None
    message: Optional[str] = None
    task_list: Optional[List[SitePlanItem]] = None
