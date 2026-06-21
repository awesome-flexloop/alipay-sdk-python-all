#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BPOpenApiAddSignContent import BPOpenApiAddSignContent
from alipay.aop.api.domain.BPOpenApiPUID import BPOpenApiPUID
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseProcessInstanceCreateModel(AlipayModel):
    add_sign_content: Optional[List[BPOpenApiAddSignContent]] = None
    context: Optional[str] = None
    creator: Optional[str] = None
    description: Optional[str] = None
    ip_role_id: Optional[str] = None
    name: Optional[str] = None
    priority: Optional[str] = None
    puid: Optional[BPOpenApiPUID] = None
    source_node_name: Optional[str] = None
    source_puid: Optional[str] = None
    sub_contexts: Optional[str] = None
