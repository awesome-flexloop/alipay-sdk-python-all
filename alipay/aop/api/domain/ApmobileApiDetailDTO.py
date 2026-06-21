#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileApiDetailDTO(AlipayModel):
    api_desc: Optional[str] = None
    bundle: Optional[str] = None
    info_name: Optional[str] = None
    info_type: Optional[str] = None
    method_info: Optional[str] = None
    permissions: Optional[str] = None
    stmt: Optional[str] = None
