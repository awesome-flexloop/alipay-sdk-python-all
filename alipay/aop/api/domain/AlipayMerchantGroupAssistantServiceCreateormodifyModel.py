#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssistantServiceVO import AssistantServiceVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantGroupAssistantServiceCreateormodifyModel(AlipayModel):
    content_id: Optional[str] = None
    group_ids: Optional[str] = None
    name: Optional[str] = None
    services: Optional[List[AssistantServiceVO]] = None
