#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ListCallDetailRecordsRequest(AlipayModel):
    agent_id: Optional[str] = None
    contact_id: Optional[str] = None
    contact_type: Optional[str] = None
    end_time: Optional[str] = None
    order_by_field: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    sort_order: Optional[str] = None
    start_time: Optional[str] = None
