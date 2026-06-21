#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiEventReportItemVO import OpenApiEventReportItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiEventReportDataResult(AlipayModel):
    async_query_id: Optional[str] = None
    async_query_status: Optional[str] = None
    items: Optional[List[OpenApiEventReportItemVO]] = None
    sync_query_result_valid: Optional[str] = None
