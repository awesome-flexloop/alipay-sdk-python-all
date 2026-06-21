#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GFAOpenAPIQueryRequest import GFAOpenAPIQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfacceptanceDetailQueryModel(AlipayModel):
    principal_id: Optional[str] = None
    query: Optional[GFAOpenAPIQueryRequest] = None
