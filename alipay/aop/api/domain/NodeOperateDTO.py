#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NodeOperateDTO(AlipayModel):
    ant_process_puid: Optional[str] = None
    biz_app: Optional[str] = None
    biz_id: Optional[str] = None
    biz_type: Optional[str] = None
    memo: Optional[str] = None
    node_display_name: Optional[str] = None
    node_duration: Optional[str] = None
    node_name: Optional[str] = None
    operate_detail: Optional[str] = None
    operate_duration: Optional[str] = None
    operate_time: Optional[str] = None
    operate_type: Optional[str] = None
    operator: Optional[str] = None
    operator_name: Optional[str] = None
    operator_work_no: Optional[str] = None
    ticket_state: Optional[str] = None
    title: Optional[str] = None
