#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VisitorConfigQueryVO(AlipayModel):
    entrance_open_config: Optional[str] = None
    entrance_open_type: Optional[str] = None
    need_owner_check: Optional[str] = None
    owner_check_config: Optional[str] = None
    owner_check_type: Optional[str] = None
    support_open: Optional[str] = None
    template_id: Optional[str] = None
