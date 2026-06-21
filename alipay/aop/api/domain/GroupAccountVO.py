#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupAccountVO(AlipayModel):
    biz_entity_type: Optional[str] = None
    collect_account_no: Optional[str] = None
    scope_item: Optional[str] = None
