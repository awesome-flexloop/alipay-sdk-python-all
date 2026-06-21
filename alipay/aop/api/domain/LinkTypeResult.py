#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkTypeResult(AlipayModel):
    level: Optional[str] = None
    link_type_code: Optional[str] = None
    link_type_name: Optional[str] = None
    parent_code: Optional[str] = None
    state: Optional[str] = None
    tnt_inst_id: Optional[str] = None
