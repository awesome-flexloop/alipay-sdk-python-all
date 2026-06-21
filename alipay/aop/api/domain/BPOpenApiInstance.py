#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BPOpenApiTask import BPOpenApiTask
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BPOpenApiInstance(AlipayModel):
    biz_context: Optional[str] = None
    biz_id: Optional[str] = None
    create_user: Optional[str] = None
    description: Optional[str] = None
    duration: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_modified: Optional[str] = None
    ip_role_id: Optional[str] = None
    modify_user: Optional[str] = None
    name: Optional[str] = None
    parent_id: Optional[str] = None
    parent_node: Optional[str] = None
    priority: Optional[str] = None
    puid: Optional[str] = None
    source_id: Optional[str] = None
    source_node_name: Optional[str] = None
    state: Optional[str] = None
    tasks: Optional[List[BPOpenApiTask]] = None
