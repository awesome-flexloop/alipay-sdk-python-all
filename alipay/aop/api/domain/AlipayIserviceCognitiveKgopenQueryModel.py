#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MapParameter import MapParameter
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCognitiveKgopenQueryModel(AlipayModel):
    online_service_code: Optional[str] = None
    params: Optional[List[MapParameter]] = None
