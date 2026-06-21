#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssistantServiceVO import AssistantServiceVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceAssistantDetailVO(AlipayModel):
    biz_type: Optional[str] = None
    content_id: Optional[str] = None
    gmt_published: Optional[str] = None
    group_ids: Optional[str] = None
    name: Optional[str] = None
    services: Optional[List[AssistantServiceVO]] = None
    status: Optional[str] = None
