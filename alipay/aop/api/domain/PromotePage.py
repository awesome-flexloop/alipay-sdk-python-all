#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromotePage(AlipayModel):
    page_id: Optional[str] = None
    page_name: Optional[str] = None
    page_status: Optional[str] = None
    type: Optional[str] = None
