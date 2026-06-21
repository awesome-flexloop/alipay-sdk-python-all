#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniResourceRule import MiniResourceRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniResourceCreateModel(AlipayModel):
    mode: Optional[str] = None
    name: Optional[str] = None
    row_num: Optional[str] = None
    rule_list: Optional[List[MiniResourceRule]] = None
    show_num: Optional[str] = None
    type: Optional[str] = None
