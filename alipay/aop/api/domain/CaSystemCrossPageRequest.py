#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CaSystemCrossPageRequest(AlipayModel):
    default_cross_page: Optional[str] = None
    default_cross_page_rule: Optional[str] = None
    pos_page_end: Optional[str] = None
    pos_page_start: Optional[str] = None
    pos_x: Optional[str] = None
    pos_y: Optional[str] = None
    seal_times: Optional[str] = None
