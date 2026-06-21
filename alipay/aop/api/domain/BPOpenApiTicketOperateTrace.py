#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BPOpenApiTicketOperateTrace(AlipayModel):
    action: Optional[str] = None
    biz_app: Optional[str] = None
    biz_id: Optional[str] = None
    display_name: Optional[str] = None
    memo: Optional[str] = None
    name: Optional[str] = None
    next_display_name: Optional[str] = None
    next_name: Optional[str] = None
    node_duration: Optional[str] = None
    operate: Optional[str] = None
    operate_duration: Optional[str] = None
    operate_time: Optional[str] = None
    operator: Optional[str] = None
    operator_name: Optional[str] = None
    origin_operator: Optional[str] = None
    origin_operator_name: Optional[str] = None
    ticket_id: Optional[str] = None
