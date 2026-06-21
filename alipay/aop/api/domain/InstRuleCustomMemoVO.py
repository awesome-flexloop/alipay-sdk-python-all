#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MemoElement import MemoElement
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstRuleCustomMemoVO(AlipayModel):
    element_list: Optional[List[MemoElement]] = None
    split_str: Optional[str] = None
