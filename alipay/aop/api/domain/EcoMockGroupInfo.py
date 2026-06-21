#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcoMockGroupInfo(AlipayModel):
    app_code: Optional[str] = None
    description: Optional[str] = None
    id: Optional[str] = None
    mock_count: Optional[str] = None
    name: Optional[str] = None
    status: Optional[str] = None
