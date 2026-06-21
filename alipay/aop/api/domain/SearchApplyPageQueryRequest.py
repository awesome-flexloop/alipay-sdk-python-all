#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchApplyPageQueryRequest(AlipayModel):
    apply_type: Optional[str] = None
    audit_status_list: Optional[str] = None
    category_code: Optional[str] = None
    name: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    service_code: Optional[str] = None
    service_id: Optional[str] = None
    start_row: Optional[str] = None
    sub_service_code: Optional[str] = None
