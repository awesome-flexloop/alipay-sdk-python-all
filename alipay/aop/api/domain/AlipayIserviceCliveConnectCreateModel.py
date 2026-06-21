#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCliveConnectCreateModel(AlipayModel):
    app_type: Optional[str] = None
    client_info: Optional[str] = None
    client_ip: Optional[str] = None
    enter_url: Optional[str] = None
    ext_values: Optional[str] = None
    group_id: Optional[str] = None
    path_id: Optional[str] = None
    priority: Optional[str] = None
    reconnect: Optional[str] = None
    server_id: Optional[str] = None
    service_token: Optional[str] = None
    session_uuid: Optional[str] = None
    src: Optional[str] = None
    visitor_id: Optional[str] = None
    visitor_name: Optional[str] = None
    visitor_type: Optional[str] = None
