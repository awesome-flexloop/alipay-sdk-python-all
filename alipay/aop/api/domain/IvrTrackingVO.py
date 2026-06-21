#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IvrTrackingVO(AlipayModel):
    callee: Optional[str] = None
    caller: Optional[str] = None
    channel_id: Optional[str] = None
    contact_id: Optional[str] = None
    enter_time: Optional[str] = None
    flow_id: Optional[str] = None
    flow_name: Optional[str] = None
    leave_time: Optional[str] = None
    node_exit_code: Optional[str] = None
    node_id: Optional[str] = None
    node_name: Optional[str] = None
    node_properties: Optional[str] = None
    node_type: Optional[str] = None
    node_variables: Optional[str] = None
