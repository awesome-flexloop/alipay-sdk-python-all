#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipmcMetaqMessageOpenMqBody(AlipayModel):
    activity_id: Optional[str] = None
    activity_instance_id: Optional[str] = None
    alipmc_message_id: Optional[str] = None
    before: Optional[str] = None
    class_alias: Optional[str] = None
    event_type: Optional[str] = None
    exception_info: Optional[str] = None
    notify_message_type: Optional[str] = None
    notify_topic: Optional[str] = None
    operator: Optional[str] = None
    out_result: Optional[str] = None
    process_code: Optional[str] = None
    process_id: Optional[str] = None
    process_instance_id: Optional[str] = None
    resumption_id: Optional[str] = None
    task_id: Optional[str] = None
