#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CallRecord(AlipayModel):
    acid: Optional[str] = None
    biz_owner: Optional[str] = None
    call_time: Optional[str] = None
    call_type: Optional[str] = None
    callee: Optional[str] = None
    caller: Optional[str] = None
    connect_status: Optional[str] = None
    cue_id: Optional[str] = None
    customer_name: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    hangup_dir: Optional[str] = None
    hangup_reason: Optional[str] = None
    ivr_time: Optional[str] = None
    manual_time: Optional[str] = None
    process: Optional[str] = None
    queue_time: Optional[str] = None
    release_time: Optional[str] = None
    ring_time: Optional[str] = None
    start_time: Optional[str] = None
    summary: Optional[str] = None
    talk_time: Optional[str] = None
