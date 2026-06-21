#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppAppcontentInternalQueryModel(AlipayModel):
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    pid: Optional[str] = None
    query_mode: Optional[str] = None
    ref_app_id: Optional[str] = None
    request_system: Optional[str] = None
    service_code_list: Optional[str] = None
