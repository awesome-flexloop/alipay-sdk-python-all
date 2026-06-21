#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SimpleOpenApiPrivilegeDetail(AlipayModel):
    display_content: Optional[str] = None
    privilege_alias_name: Optional[str] = None
    privilege_id: Optional[str] = None
    privilege_name: Optional[str] = None
