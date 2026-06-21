#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RpaCrawlerQueryCriteriaVO import RpaCrawlerQueryCriteriaVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiRpacrawlerQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    function_type: Optional[str] = None
    offset: Optional[str] = None
    out_biz_no: Optional[str] = None
    page_size: Optional[str] = None
    query_criteria: Optional[List[RpaCrawlerQueryCriteriaVO]] = None
    sync_task_status: Optional[str] = None
    task_id: Optional[str] = None
