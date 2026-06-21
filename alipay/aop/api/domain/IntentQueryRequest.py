#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IntentQueryRequest(AlipayModel):
    action_src: Optional[str] = None
    client_os: Optional[str] = None
    client_version: Optional[str] = None
    current_city: Optional[str] = None
    location: Optional[str] = None
    nlu_json_param: Optional[str] = None
    open_id: Optional[str] = None
    query: Optional[str] = None
    query_id: Optional[str] = None
    scene_code: Optional[str] = None
    search_src: Optional[str] = None
    session_id: Optional[str] = None
    uid: Optional[str] = None
