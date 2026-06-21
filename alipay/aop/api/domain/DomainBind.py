#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DomainBind(AlipayModel):
    bind_id: Optional[str] = None
    domain_name: Optional[str] = None
    function_name: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    is_custom: Optional[str] = None
    need_sign: Optional[str] = None
    path: Optional[str] = None
