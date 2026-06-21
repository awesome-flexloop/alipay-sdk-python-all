#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TreeDetailData(AlipayModel):
    apply_time: Optional[str] = None
    certificate_id: Optional[str] = None
    cooperation: Optional[str] = None
    tree_alias: Optional[str] = None
    tree_type: Optional[str] = None
