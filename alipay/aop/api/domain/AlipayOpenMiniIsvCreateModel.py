#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreateMiniRequest import CreateMiniRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniIsvCreateModel(AlipayModel):
    create_mini_request: Optional[CreateMiniRequest] = None
