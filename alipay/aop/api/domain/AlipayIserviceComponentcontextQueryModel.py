#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceComponentcontextQueryModel(AlipayModel):
    request_id: Optional[str] = None
    source_component_code: Optional[str] = None
    target_component_code: Optional[str] = None
