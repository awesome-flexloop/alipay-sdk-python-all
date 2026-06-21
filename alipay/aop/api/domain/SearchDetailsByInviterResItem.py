#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AuthResourceContent import AuthResourceContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchDetailsByInviterResItem(AlipayModel):
    record_id: Optional[str] = None
    resources: Optional[List[AuthResourceContent]] = None
