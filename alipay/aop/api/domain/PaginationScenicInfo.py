#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScenicInfo import ScenicInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaginationScenicInfo(AlipayModel):
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    scenic_info: Optional[List[ScenicInfo]] = None
    total_count: Optional[str] = None
    total_page: Optional[str] = None
