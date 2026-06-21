#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchOpenStatusRequest(AlipayModel):
    action: Optional[str] = None
    apply_type: Optional[str] = None
    box_id: Optional[str] = None
    close_reason: Optional[str] = None
    service_code: Optional[str] = None
