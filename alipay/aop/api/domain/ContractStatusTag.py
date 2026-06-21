#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractStatusTag(AlipayModel):
    tag_code: Optional[str] = None
    tag_desc: Optional[str] = None
    tag_view: Optional[str] = None
