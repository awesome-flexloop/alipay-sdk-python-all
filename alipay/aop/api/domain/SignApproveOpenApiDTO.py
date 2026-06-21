#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignApproveOpenApiDTO(AlipayModel):
    process_ids: Optional[str] = None
    process_type: Optional[str] = None
