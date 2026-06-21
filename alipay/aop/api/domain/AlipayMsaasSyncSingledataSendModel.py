#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasSyncSingledataSendModel(AlipayModel):
    app_max_version: Optional[str] = None
    app_min_version: Optional[str] = None
    binary_payload: Optional[str] = None
    biz_tag: Optional[str] = None
    biz_type: Optional[str] = None
    client_app: Optional[str] = None
    device_id: Optional[str] = None
    immediate_sync: Optional[str] = None
    link_token: Optional[str] = None
    open_id: Optional[str] = None
    os_type: Optional[str] = None
    payload: Optional[str] = None
    third_msg_id: Optional[str] = None
    valid_end: Optional[str] = None
    valid_start: Optional[str] = None
