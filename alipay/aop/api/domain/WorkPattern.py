#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WorkPatternDetail import WorkPatternDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorkPattern(AlipayModel):
    direction: Optional[str] = None
    ext_param: Optional[str] = None
    max_work_time: Optional[str] = None
    work_count: Optional[str] = None
    work_pattern_detail_list: Optional[List[WorkPatternDetail]] = None
    work_pattern_id: Optional[str] = None
