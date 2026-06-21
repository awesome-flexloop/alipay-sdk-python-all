#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizOrderQueryResponse(AlipayModel):
    action: Optional[str] = None
    action_mode: Optional[str] = None
    apply_id: Optional[str] = None
    biz_context_info: Optional[str] = None
    biz_id: Optional[str] = None
    biz_type: Optional[str] = None
    create_time: Optional[str] = None
    op_id: Optional[str] = None
    request_id: Optional[str] = None
    result_code: Optional[str] = None
    result_desc: Optional[str] = None
    status: Optional[str] = None
    sub_status: Optional[str] = None
    update_time: Optional[str] = None
