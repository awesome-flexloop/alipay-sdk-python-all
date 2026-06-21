#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceFixTaskproblemQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    item_id: Optional[str] = None
    problem_level_1: Optional[str] = None
    problem_level_2: Optional[str] = None
    rule_scene: Optional[str] = None
    scope: Optional[str] = None
