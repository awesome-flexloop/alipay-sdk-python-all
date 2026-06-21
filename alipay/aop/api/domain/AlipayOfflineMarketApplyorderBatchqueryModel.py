#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineMarketApplyorderBatchqueryModel(AlipayModel):
    action: Optional[str] = None
    apply_ids: Optional[str] = None
    biz_id: Optional[str] = None
    biz_type: Optional[str] = None
    end_time: Optional[str] = None
    op_id: Optional[str] = None
    op_role: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    request_ids: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
