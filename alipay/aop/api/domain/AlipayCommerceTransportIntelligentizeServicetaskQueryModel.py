#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeServicetaskQueryModel(AlipayModel):
    corp_id: Optional[str] = None
    ext_param: Optional[str] = None
    request_id: Optional[str] = None
    service_task_id: Optional[str] = None
