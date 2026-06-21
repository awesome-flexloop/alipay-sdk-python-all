#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseFunctionLogQueryModel(AlipayModel):
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    desc: Optional[str] = None
    end: Optional[str] = None
    function_name: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    show_system_log: Optional[str] = None
    start: Optional[str] = None
    trace_id: Optional[str] = None
    user_query: Optional[str] = None
