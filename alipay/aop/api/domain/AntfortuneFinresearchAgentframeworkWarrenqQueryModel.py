#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneFinresearchAgentframeworkWarrenqQueryModel(AlipayModel):
    input: Optional[str] = None
    service_id: Optional[str] = None
    tags: Optional[str] = None
